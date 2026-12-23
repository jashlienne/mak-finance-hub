from django.db import models

from apps.platform.core.models import BaseModel


class AlertEvent(BaseModel):
    key = models.CharField(max_length=60, db_index=True)
    severity = models.CharField(max_length=10)
    message = models.CharField(max_length=255)
    link = models.CharField(max_length=120, blank=True)
    resolved_at = models.DateTimeField(null=True, blank=True)
