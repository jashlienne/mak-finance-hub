from dataclasses import dataclass
from decimal import Decimal

from apps.platform.core.exceptions import ValidationDomainError
from apps.platform.core.state import State, StateMachine, machine


@machine
class RefundStatus(StateMachine):
    key = "refund"
    states = (State("DRAFT", "Draft"), State("WAITING_APPROVAL", "Waiting approval", "warn"), State("APPROVED", "Approved", "good"),
              State("REJECTED", "Rejected", "bad"), State("PAID_OUT", "Money returned", "good"))
    transitions = {"DRAFT": ("WAITING_APPROVAL",), "WAITING_APPROVAL": ("APPROVED", "REJECTED"), "APPROVED": ("PAID_OUT",)}


def validate_refund_amount(order_total: Decimal, already_refunded: Decimal, requested: Decimal):
    if requested <= 0:
        raise ValidationDomainError("Refund must be more than zero.")
    if already_refunded + requested > order_total:
        raise ValidationDomainError("Refund is more than the amount paid.")


@dataclass(frozen=True)
class RefundSplit:
    """How a refund unwinds the order, in proportion. MDR is NOT refunded by the gateway."""
    partner_share: Decimal
    commission: Decimal
    platform_fee: Decimal
    delivery_fee: Decimal


def split_refund(*, requested: Decimal, order_total: Decimal, food_partner_share: Decimal, commission: Decimal,
                 platform_fee: Decimal, delivery_fee: Decimal) -> RefundSplit:
    raise NotImplementedError    # TODO(server): pro-rata with rounding remainder pushed to the largest component
