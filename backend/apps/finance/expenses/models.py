from django.conf import settings
from django.db import models

from apps.platform.core.models import BaseModel, MoneyField


class Expense(BaseModel):
    expense_date = models.DateField()
    category = models.CharField(max_length=40)
    title = models.CharField(max_length=160)
    amount = MoneyField()
    payment_method = models.CharField(max_length=40, default="Corporate Bank")
    is_recurring = models.BooleanField(default=False)           # TODO: auto-repeat job
    status = models.CharField(max_length=20, default="WAITING_APPROVAL")
    approval = models.ForeignKey("approvals.ApprovalRequest", null=True, blank=True, on_delete=models.PROTECT, related_name="+")
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+")
    void_reason = models.TextField(blank=True)
