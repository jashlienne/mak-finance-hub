from django.conf import settings
from django.db import models

from apps.platform.core.models import AppendOnlyModel, MoneyField


class WalletTransaction(AppendOnlyModel):
    kind = models.CharField(max_length=12)                      # TOP_UP | USAGE | ADJUSTMENT
    amount = MoneyField()                                       # signed
    occurred_on = models.DateField()
    order = models.ForeignKey("orders.OrderSnapshot", null=True, blank=True, on_delete=models.PROTECT, related_name="wallet_txs")
    provider_ref = models.CharField(max_length=60, blank=True)
    journal_entry = models.ForeignKey("ledger.JournalEntry", null=True, on_delete=models.PROTECT, related_name="+")
    recorded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+")
