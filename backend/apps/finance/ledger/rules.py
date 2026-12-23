"""
Posting rules: one small class per business event. This file IS the accounting policy.
Each rule is pure (event in, journal lines out) so the finance person can read and sign it off.
"""
from abc import ABC, abstractmethod
from typing import ClassVar, List, Type

from apps.finance import events as ev
from apps.platform.core.registry import Registry

from .chart import Acc
from .domain import LineBuilder, LineSpec

POSTING_RULES: Registry = Registry("posting rules")


class PostingRule(ABC):
    event_type: ClassVar[Type[ev.FinanceEvent]]

    @abstractmethod
    def lines(self, e) -> List[LineSpec]: ...

    def description(self, e) -> str:
        return f"{self.event_type.__name__} {e.reference}"


def rule(cls):
    POSTING_RULES.register(cls.event_type.__name__, cls())
    return cls


@rule
class OrderRecordedRule(PostingRule):
    event_type = ev.OrderRecorded

    def lines(self, e):
        return (LineBuilder()
                .debit(Acc.TNG_CLEARING, e.total, "Customer paid via TNG")
                .credit(Acc.PARTNER_PAYABLE, e.partner_share, "Owed to chef / merchant")
                .credit(Acc.COMMISSION, e.commission)
                .credit(Acc.PLATFORM_FEE, e.platform_fee)
                .credit(Acc.DELIVERY_FEE, e.delivery_fee)
                .build())


@rule
class TngSettledRule(PostingRule):
    event_type = ev.TngSettled

    def lines(self, e):
        return (LineBuilder()
                .debit(Acc.BANK, e.gross - e.mdr, "TNG paid out net of fee")
                .debit(Acc.TNG_MDR, e.mdr)
                .credit(Acc.TNG_CLEARING, e.gross)
                .build())


@rule
class WalletToppedUpRule(PostingRule):
    event_type = ev.WalletToppedUp

    def lines(self, e):
        return LineBuilder().debit(Acc.LALAMOVE_WALLET, e.amount, "Prepaid, not an expense yet").credit(Acc.BANK, e.amount).build()


@rule
class DeliveryCostConfirmedRule(PostingRule):
    event_type = ev.DeliveryCostConfirmed

    def lines(self, e):
        return LineBuilder().debit(Acc.DELIVERY_COST, e.cost, "Used from wallet").credit(Acc.LALAMOVE_WALLET, e.cost).build()


@rule
class PayoutReleasedRule(PostingRule):
    event_type = ev.PayoutReleased

    def lines(self, e):
        return LineBuilder().debit(Acc.PARTNER_PAYABLE, e.amount).credit(Acc.BANK, e.amount).build()


@rule
class RefundApprovedRule(PostingRule):
    """MDR is not refunded by the gateway, so it stays booked as a cost."""
    event_type = ev.RefundApproved

    def lines(self, e):
        total = e.partner_share_reversed + e.commission_reversed + e.platform_fee_reversed + e.delivery_fee_reversed
        return (LineBuilder()
                .debit(Acc.PARTNER_PAYABLE, e.partner_share_reversed)
                .debit(Acc.COMMISSION, e.commission_reversed)
                .debit(Acc.PLATFORM_FEE, e.platform_fee_reversed)
                .debit(Acc.DELIVERY_FEE, e.delivery_fee_reversed)
                .credit(Acc.BANK, total, "Cash returned to customer")
                .build())
