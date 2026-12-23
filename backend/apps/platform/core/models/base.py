import uuid

from django.db import models

from apps.platform.core.exceptions import InvalidStateError


class BaseModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class AppendOnlyModel(BaseModel):
    """Insert only. Corrections are new rows (reversals); the DB also locks these tables (db/ scripts)."""

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        if not self._state.adding:
            raise InvalidStateError(f"{self.__class__.__name__} is append-only.")
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        raise InvalidStateError(f"{self.__class__.__name__} cannot be deleted.")
