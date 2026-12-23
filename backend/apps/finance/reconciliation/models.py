from django.conf import settings
from django.db import models

from apps.platform.core.models import BaseModel, MoneyField


class StatementImport(BaseModel):
    provider = models.CharField(max_length=20)
    file_name = models.CharField(max_length=200, blank=True)
    file_sha256 = models.CharField(max_length=64)
    row_count = models.PositiveIntegerField()
    imported_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+")

    class Meta:
        constraints = [models.UniqueConstraint(fields=["provider", "file_sha256"], name="uniq_statement_file")]


class StatementEntry(BaseModel):
    statement = models.ForeignKey(StatementImport, on_delete=models.PROTECT, related_name="entries")
    provider = models.CharField(max_length=20, db_index=True)
    external_id = models.CharField(max_length=80)
    order_ref = models.CharField(max_length=40, blank=True)
    order = models.ForeignKey("orders.OrderSnapshot", null=True, blank=True, on_delete=models.PROTECT, related_name="+")
    occurred_on = models.DateField()
    amount = MoneyField()
    fee = MoneyField(default=0)
    expected_amount = MoneyField(null=True, blank=True)
    variance = MoneyField(null=True, blank=True)
    status = models.CharField(max_length=24)
    strategy = models.CharField(max_length=20, default="exact")
    archived_at = models.DateTimeField(null=True, blank=True)     # "purge" is archive; nothing is deleted
