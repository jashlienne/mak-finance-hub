from django.contrib.auth.models import AbstractUser
from django.db import models

from apps.platform.core.enums import Module, Role, as_choices


class User(AbstractUser):
    email = models.EmailField(unique=True)


class ModuleRole(models.Model):
    """One role per module per user. CRM and ITSM add their own rows; nobody gets two login systems."""

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="module_roles")
    module = models.CharField(max_length=12, choices=as_choices(Module))
    role = models.CharField(max_length=20, choices=as_choices(Role))

    class Meta:
        constraints = [models.UniqueConstraint(fields=["user", "module"], name="uniq_user_module")]
