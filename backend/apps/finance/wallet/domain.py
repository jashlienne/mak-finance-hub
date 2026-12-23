"""Lalamove prepaid wallet. Pure rules; the balance is always derived from transactions, never stored."""
from dataclasses import dataclass
from decimal import Decimal
from enum import Enum
from typing import Iterable

from apps.platform.core.money import Money


class WalletTxKind(str, Enum):
    TOP_UP = "TOP_UP"          # + we add money
    USAGE = "USAGE"            # - a delivery was charged
    ADJUSTMENT = "ADJUSTMENT"  # +/- corrections from the provider statement


@dataclass(frozen=True)
class WalletTx:
    kind: WalletTxKind
    amount: Money              # signed: top-ups positive, usage negative


def balance(txs: Iterable[WalletTx]) -> Money:
    total = Money.zero()
    for t in txs:
        total = total + t.amount
    return total


def is_low(current: Money, threshold: Decimal) -> bool:
    return current.amount < threshold


def delivery_margin(delivery_fee: Money, wallet_cost: Money) -> Money:
    """Positive = we earned on delivery; negative = we subsidised it."""
    return delivery_fee - wallet_cost
