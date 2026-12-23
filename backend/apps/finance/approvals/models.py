from django.conf import settings
from django.db import models

from apps.platform.core.models import AppendOnlyModel, BaseModel, MoneyField


class ApprovalRequest(BaseModel):
    kind = models.CharField(max_length=20)
    target_type = models.CharField(max_length=80)
    target_id = models.UUIDField()
    amount = MoneyField(default=0)
    note = models.TextField(blank=True)
    status = models.CharField(max_length=10, default="PENDING")
    levels_required = models.PositiveSmallIntegerField(default=1)
    requested_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+")

    class Meta:
        indexes = [models.Index(fields=["status", "kind"]), models.Index(fields=["target_type", "target_id"])]


class ApprovalDecision(AppendOnlyModel):
    """Every decision is its own row, so multi-level approval and the timeline come for free."""
    request = models.ForeignKey(ApprovalRequest, on_delete=models.PROTECT, related_name="decisions")
    decided_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+")
    decision = models.CharField(max_length=10)
    note = models.TextField(blank=True)
