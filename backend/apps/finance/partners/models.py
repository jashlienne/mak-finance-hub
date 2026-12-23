from django.db import models

from apps.platform.core.enums import as_choices
from apps.platform.core.models import BaseModel

from .enums import PartnerKind


class Partner(BaseModel):
    """Chef or merchant. TODO(crm): point at the CRM company/contact table instead of duplicating names."""

    display_name = models.CharField(max_length=120)
    kind = models.CharField(max_length=10, choices=as_choices(PartnerKind))
    commission_rate = models.DecimalField(max_digits=5, decimal_places=4, null=True, blank=True)  # overrides the default rate card
    is_active = models.BooleanField(default=True)


class PartnerBankAccount(BaseModel):
    partner = models.ForeignKey(Partner, on_delete=models.PROTECT, related_name="bank_accounts")
    bank_name = models.CharField(max_length=80)
    account_number = models.TextField()              # EncryptedTextField once the cipher is wired
    is_current = models.BooleanField(default=True)
    is_verified = models.BooleanField(default=False)
    hold_until = models.DateTimeField(null=True, blank=True)   # new details are held before money moves
