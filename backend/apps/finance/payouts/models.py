from django.conf import settings
from django.db import models

from apps.platform.core.models import BaseModel, MoneyField


class PayoutBatch(BaseModel):
    reference = models.CharField(max_length=40, unique=True)           # PAY-20261223-1
    status = models.CharField(max_length=12, default="DRAFT")
    approval = models.ForeignKey("approvals.ApprovalRequest", null=True, blank=True, on_delete=models.PROTECT, related_name="+")
    prepared_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+")
    released_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.PROTECT, related_name="+")
    released_at = models.DateTimeField(null=True, blank=True)
    journal_entry = models.ForeignKey("ledger.JournalEntry", null=True, blank=True, on_delete=models.PROTECT, related_name="+")


class PayoutLine(BaseModel):
    batch = models.ForeignKey(PayoutBatch, on_delete=models.PROTECT, related_name="lines")
    partner = models.ForeignKey("partners.Partner", on_delete=models.PROTECT, related_name="+")
    orders = models.ManyToManyField("orders.OrderSnapshot", related_name="payout_lines")
    gross = MoneyField()
    net = MoneyField()                                                  # gross minus refunds already taken
    status = models.CharField(max_length=8, default="READY")           # READY | HELD | PAID
    hold_reason = models.CharField(max_length=80, blank=True)
