"""Shared vocabulary. Pure Python so scripts and the frontend contract export can import it."""
from enum import Enum


class StrEnum(str, Enum):
    def __str__(self) -> str:
        return self.value


def as_choices(enum_cls):
    return [(m.value, m.name.replace("_", " ").title()) for m in enum_cls]


class Module(StrEnum):
    FINANCE = "finance"
    CRM = "crm"
    ITSM = "itsm"


class Role(StrEnum):
    SUPERADMIN = "superadmin"      # the boss
    FINANCE_STAFF = "finance_staff"
    SALES_MANAGER = "sales_manager"
    SALES_REP = "sales_rep"
    PARTNER = "partner"
    AUDITOR = "auditor"
    IT_ADMIN = "it_admin"
    SYSTEM = "system"              # posting engine, importers, scheduled jobs
