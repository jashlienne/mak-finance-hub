"""
Continuity checks. Every module promises something about the books; these classes verify the
promises. Run nightly (`python manage.py check_invariants`) and after every import.
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass

from apps.platform.core.registry import Registry

INVARIANTS: Registry = Registry("invariants")


@dataclass(frozen=True)
class InvariantResult:
    key: str
    ok: bool
    detail: str = ""


class Invariant(ABC):
    key: str

    @abstractmethod
    def check(self) -> InvariantResult: ...


class TrialBalanceIsZero(Invariant):
    key = "ledger.trial_balance_zero"

    def check(self) -> InvariantResult:
        # TODO(server): sum(debits) - sum(credits) over JournalLine must equal 0.00
        raise NotImplementedError


class PartnerPayableMatchesOrders(Invariant):
    key = "partners.payable_matches_orders"

    def check(self) -> InvariantResult:
        # TODO(server): ledger balance of 2000 == sum(partner_share of unpaid orders) - refunds
        raise NotImplementedError


class WalletMatchesLedger(Invariant):
    key = "wallet.balance_matches_ledger"

    def check(self) -> InvariantResult:
        # TODO(server): sum(WalletTransaction.amount) == ledger balance of 1200
        raise NotImplementedError


for _cls in (TrialBalanceIsZero, PartnerPayableMatchesOrders, WalletMatchesLedger):
    INVARIANTS.register(_cls.key, _cls())
