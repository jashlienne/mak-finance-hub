"""Pure ledger rules. No Django."""
from dataclasses import dataclass
from decimal import Decimal
from typing import Iterable, List

from apps.platform.core.exceptions import UnbalancedEntryError, ValidationDomainError

from .chart import AccountSpec
from .enums import EntrySide

TWO_PLACES = Decimal("0.01")


@dataclass(frozen=True)
class LineSpec:
    account_code: str
    side: str
    amount: Decimal
    memo: str = ""


class LineBuilder:
    """Fluent builder used by posting rules. Zero amounts are skipped so rules stay readable."""

    def __init__(self):
        self._lines: List[LineSpec] = []

    def debit(self, account: AccountSpec, amount: Decimal, memo: str = "") -> "LineBuilder":
        return self._add(account, EntrySide.DEBIT, amount, memo)

    def credit(self, account: AccountSpec, amount: Decimal, memo: str = "") -> "LineBuilder":
        return self._add(account, EntrySide.CREDIT, amount, memo)

    def _add(self, account, side, amount, memo):
        if amount != 0:
            self._lines.append(LineSpec(account.code, side.value, amount, memo))
        return self

    def build(self) -> List[LineSpec]:
        validate_lines(self._lines)
        return list(self._lines)


def validate_lines(lines: Iterable[LineSpec]) -> Decimal:
    """2+ lines, positive 2-decimal amounts, debits == credits."""
    lines = list(lines)
    if len(lines) < 2:
        raise UnbalancedEntryError("An entry needs at least two lines.")
    debit = credit = Decimal("0")
    for line in lines:
        if not isinstance(line.amount, Decimal):
            raise ValidationDomainError("Amounts must be Decimal, never float.")
        if line.amount <= 0 or line.amount != line.amount.quantize(TWO_PLACES):
            raise ValidationDomainError(f"Amount must be positive with 2 decimals: {line.amount}")
        if line.side == EntrySide.DEBIT.value:
            debit += line.amount
        else:
            credit += line.amount
    if debit != credit:
        raise UnbalancedEntryError(f"Debits {debit} do not equal credits {credit}.")
    return debit


def reverse_lines(lines: Iterable[LineSpec]) -> List[LineSpec]:
    flip = {EntrySide.DEBIT.value: EntrySide.CREDIT.value, EntrySide.CREDIT.value: EntrySide.DEBIT.value}
    return [LineSpec(l.account_code, flip[l.side], l.amount, f"Reversal: {l.memo}".strip()) for l in lines]
