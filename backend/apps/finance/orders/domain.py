"""
Order economics: the ONE place the split is calculated. Pure Python, no Django.

  customer pays   = food + platform fee + delivery fee
  commission      = food x commission rate
  partner share   = food - commission
  gateway MDR     = customer total x MDR rate
  delivery margin = delivery fee - actual Lalamove cost   (known later, from the wallet usage)
  platform net    = commission + platform fee + delivery margin - MDR
Shared test cases: /contract/order_economics_cases.json (backend AND frontend must pass them).
"""
from dataclasses import dataclass
from decimal import Decimal
from typing import Optional

from apps.platform.core.exceptions import ValidationDomainError
from apps.platform.core.money import Money
from apps.platform.core.state import State, StateMachine, machine


@dataclass(frozen=True)
class RateCard:
    commission_rate: Decimal
    mdr_rate: Decimal

    def __post_init__(self):
        for name in ("commission_rate", "mdr_rate"):
            if not (Decimal("0") <= getattr(self, name) < Decimal("1")):
                raise ValidationDomainError(f"{name} must be between 0 and 1.")


@dataclass(frozen=True)
class OrderInput:
    food_subtotal: Money
    platform_fee: Money
    customer_delivery_fee: Money

    def __post_init__(self):
        if self.food_subtotal.amount <= 0:
            raise ValidationDomainError("Food subtotal must be more than zero.")
        if self.platform_fee.amount < 0 or self.customer_delivery_fee.amount < 0:
            raise ValidationDomainError("Fees cannot be negative.")


@dataclass(frozen=True)
class OrderEconomics:
    total: Money
    commission: Money
    partner_share: Money
    estimated_mdr: Money


@dataclass(frozen=True)
class OrderFinancials:
    """One order as the P&L sees it. Lalamove cost may be unknown until the wallet usage is confirmed."""
    order: OrderInput
    economics: OrderEconomics
    mdr: Money
    lalamove_cost: Optional[Money] = None

    @property
    def delivery_margin(self) -> Money:
        return Money.zero() if self.lalamove_cost is None else self.order.customer_delivery_fee - self.lalamove_cost

    @property
    def platform_net(self) -> Money:
        return self.economics.commission + self.order.platform_fee + self.delivery_margin - self.mdr


def compute_economics(order: OrderInput, rates: RateCard) -> OrderEconomics:
    total = order.food_subtotal + order.platform_fee + order.customer_delivery_fee
    commission = order.food_subtotal.times(rates.commission_rate)
    return OrderEconomics(total, commission, order.food_subtotal - commission, total.times(rates.mdr_rate))


# ---- state machines (shared with the frontend through the contract export) ----
@machine
class OrderStatus(StateMachine):
    key = "order.status"
    states = (State("ACTIVE", "Active", "good"), State("PARTIALLY_REFUNDED", "Partly refunded", "warn"),
              State("REFUNDED", "Refunded", "neutral"), State("CANCELLED", "Cancelled", "neutral"))
    transitions = {"ACTIVE": ("PARTIALLY_REFUNDED", "REFUNDED", "CANCELLED"), "PARTIALLY_REFUNDED": ("REFUNDED",)}


@machine
class TngStatus(StateMachine):
    key = "order.tng"
    states = (State("PENDING_SETTLEMENT", "Pending settlement", "warn"), State("MATCHED", "Matched", "good"),
              State("AMOUNT_MISMATCH", "Amount mismatch", "bad"))
    transitions = {"PENDING_SETTLEMENT": ("MATCHED", "AMOUNT_MISMATCH"), "AMOUNT_MISMATCH": ("MATCHED",)}


@machine
class DeliveryRecon(StateMachine):
    key = "order.delivery_recon"
    states = (State("UNRECONCILED", "Unreconciled"), State("MATCHED_PROFITABLE", "Profitable", "good"),
              State("MATCHED_SUBSIDIZED", "Subsidised", "warn"), State("SURCHARGE_ALERT", "Surcharge alert", "bad"))
    transitions = {"UNRECONCILED": ("MATCHED_PROFITABLE", "MATCHED_SUBSIDIZED", "SURCHARGE_ALERT")}


@machine
class OrderPayout(StateMachine):
    key = "order.payout"
    states = (State("UNPAID", "Unpaid"), State("BATCHED", "In a payout batch", "warn"), State("PAID", "Paid", "good"))
    transitions = {"UNPAID": ("BATCHED",), "BATCHED": ("UNPAID", "PAID")}
