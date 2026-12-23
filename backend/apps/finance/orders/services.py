from decimal import Decimal

from django.conf import settings
from django.db import transaction
from django.utils import timezone

from apps.finance.events import OrderRecorded
from apps.finance.hub.access import Capability
from apps.finance.hub.base import FinanceService
from apps.finance.ledger.posting import PostingEngine
from apps.finance.partners.models import Partner
from apps.platform.core.exceptions import NotFoundError
from apps.platform.core.money import Money

from .domain import OrderInput, RateCard, compute_economics
from .models import OrderLifecycle, OrderSnapshot
from .repositories import OrderRepository


def rate_card_from_settings() -> RateCard:
    return RateCard(Decimal(str(settings.FINANCE_COMMISSION_RATE)), Decimal(str(settings.FINANCE_MDR_RATE)))


class OrderService(FinanceService):
    def __init__(self, actor, policy=None, rates=None, orders=None, posting=None):
        super().__init__(actor, policy)
        self._rates = rates or rate_card_from_settings()
        self._orders = orders or OrderRepository()
        self._posting = posting or PostingEngine()

    def preview(self, *, food_subtotal, platform_fee, customer_delivery_fee):
        """What the Record order form shows. The server does the maths, never the browser."""
        self._require(Capability.RECORD_ORDER)
        order = OrderInput(Money(food_subtotal), Money(platform_fee), Money(customer_delivery_fee))
        return order, compute_economics(order, self._rates)

    def record_order(self, *, partner_id, customer_name, food_subtotal, platform_fee, customer_delivery_fee,
                     ordered_at=None, external_order_id=""):
        self._require(Capability.RECORD_ORDER)
        try:
            partner = Partner.objects.get(pk=partner_id, is_active=True)
        except Partner.DoesNotExist as exc:
            raise NotFoundError("Partner not found.") from exc
        ordered_at = ordered_at or timezone.now()
        order, econ = self.preview(food_subtotal=food_subtotal, platform_fee=platform_fee,
                                   customer_delivery_fee=customer_delivery_fee)
        with transaction.atomic():
            snap = OrderSnapshot.objects.create(
                order_ref=self._orders.next_ref(ordered_at.year), external_order_id=external_order_id,
                ordered_at=ordered_at, partner=partner, customer_name=customer_name,
                food_subtotal=order.food_subtotal.amount, platform_fee=order.platform_fee.amount,
                customer_delivery_fee=order.customer_delivery_fee.amount, total_amount=econ.total.amount,
                commission_rate=self._rates.commission_rate, commission_amount=econ.commission.amount,
                partner_share=econ.partner_share.amount, mdr_rate=self._rates.mdr_rate,
                estimated_mdr=econ.estimated_mdr.amount, recorded_by=self._actor)
            OrderLifecycle.objects.create(order=snap)
            # Same transaction: the order and its journal entry exist together or not at all.
            self._posting.post(OrderRecorded(
                source_id=str(snap.pk), reference=snap.order_ref, entry_date=ordered_at.date(),
                total=econ.total.amount, partner_share=econ.partner_share.amount, commission=econ.commission.amount,
                platform_fee=order.platform_fee.amount, delivery_fee=order.customer_delivery_fee.amount))
            self._audit("order.recorded", target=snap, metadata={"order_ref": snap.order_ref})
        return snap
