from django.conf import settings
from django.db import models

from apps.platform.core.models import AppendOnlyModel, BaseModel, MoneyField


class OrderSnapshot(AppendOnlyModel):
    """Money facts frozen at record time, with the rates used then. Statuses live in OrderLifecycle."""

    order_ref = models.CharField(max_length=40, unique=True)            # MAK-2026-1001
    external_order_id = models.CharField(max_length=60, blank=True)
    ordered_at = models.DateTimeField(db_index=True)
    partner = models.ForeignKey("partners.Partner", on_delete=models.PROTECT, related_name="orders")
    customer_name = models.TextField()                                   # EncryptedTextField later; no phone stored
    food_subtotal = MoneyField()
    platform_fee = MoneyField()
    customer_delivery_fee = MoneyField()
    total_amount = MoneyField()
    commission_rate = models.DecimalField(max_digits=5, decimal_places=4)
    commission_amount = MoneyField()
    partner_share = MoneyField()
    mdr_rate = models.DecimalField(max_digits=5, decimal_places=4)
    estimated_mdr = MoneyField()
    recorded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+")


class OrderLifecycle(BaseModel):
    """What changes after recording. Every status field is backed by a StateMachine in orders/domain.py."""

    order = models.OneToOneField(OrderSnapshot, on_delete=models.PROTECT, related_name="lifecycle")
    status = models.CharField(max_length=20, default="ACTIVE")
    tng_status = models.CharField(max_length=20, default="PENDING_SETTLEMENT")
    tng_mdr_actual = MoneyField(null=True, blank=True)
    delivery_status = models.CharField(max_length=12, default="DISPATCHED")
    lalamove_cost = MoneyField(null=True, blank=True)
    delivery_recon_status = models.CharField(max_length=20, default="UNRECONCILED")
    payout_status = models.CharField(max_length=8, default="UNPAID", db_index=True)
