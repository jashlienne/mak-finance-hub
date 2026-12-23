"""
Business events. A service announces WHAT happened; posting rules decide the journal lines.
Plain frozen dataclasses: no Django, easy to test, one place to see everything that moves money.
"""
from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from typing import ClassVar


@dataclass(frozen=True)
class FinanceEvent:
    source_type: ClassVar[str] = ""
    source_id: str          # UUID of the thing that happened
    reference: str          # human ref, e.g. MAK-2026-1001
    entry_date: date


@dataclass(frozen=True)
class OrderRecorded(FinanceEvent):
    source_type: ClassVar[str] = "order"
    total: Decimal = Decimal("0")
    partner_share: Decimal = Decimal("0")
    commission: Decimal = Decimal("0")
    platform_fee: Decimal = Decimal("0")
    delivery_fee: Decimal = Decimal("0")


@dataclass(frozen=True)
class TngSettled(FinanceEvent):
    source_type: ClassVar[str] = "tng_settlement"
    gross: Decimal = Decimal("0")
    mdr: Decimal = Decimal("0")


@dataclass(frozen=True)
class WalletToppedUp(FinanceEvent):
    source_type: ClassVar[str] = "wallet_topup"
    amount: Decimal = Decimal("0")


@dataclass(frozen=True)
class DeliveryCostConfirmed(FinanceEvent):
    source_type: ClassVar[str] = "delivery_cost"
    cost: Decimal = Decimal("0")


@dataclass(frozen=True)
class PayoutReleased(FinanceEvent):
    source_type: ClassVar[str] = "payout"
    amount: Decimal = Decimal("0")


@dataclass(frozen=True)
class RefundApproved(FinanceEvent):
    source_type: ClassVar[str] = "refund"
    partner_share_reversed: Decimal = Decimal("0")
    commission_reversed: Decimal = Decimal("0")
    platform_fee_reversed: Decimal = Decimal("0")
    delivery_fee_reversed: Decimal = Decimal("0")
