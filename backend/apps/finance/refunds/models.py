from django.conf import settings
from django.db import models

from apps.platform.core.models import BaseModel, MoneyField


class RefundRequest(BaseModel):
    reference = models.CharField(max_length=40, unique=True)
    order = models.ForeignKey("orders.OrderSnapshot", on_delete=models.PROTECT, related_name="refunds")
    amount = MoneyField()
    reason = models.TextField()
    status = models.CharField(max_length=20, default="DRAFT")
    approval = models.ForeignKey("approvals.ApprovalRequest", null=True, blank=True, on_delete=models.PROTECT, related_name="+")
    requested_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+")
