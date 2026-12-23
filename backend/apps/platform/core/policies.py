"""Capability policy. Each module registers its own role -> capability map."""
from typing import Dict, FrozenSet

from .enums import Module
from .exceptions import PermissionDeniedError
from .registry import Registry

CAPABILITY_MAPS: Registry = Registry("capability maps")      # key: module name -> {role: frozenset(cap)}


class Policy:
    def __init__(self, capabilities: FrozenSet):
        self._caps = capabilities

    def can(self, capability) -> bool:
        return capability in self._caps

    def require(self, capability) -> None:
        if not self.can(capability):
            raise PermissionDeniedError(f"Not allowed: {capability}")


def policy_for_role(role, module) -> Policy:
    caps: Dict = CAPABILITY_MAPS.get(module)
    return Policy(caps.get(role, frozenset()))


def policy_for(actor, module) -> Policy:
    """A user may hold one role per module (accounts.ModuleRole)."""
    if getattr(actor, "is_superuser", False):
        return policy_for_role("superadmin", module)
    role = actor.module_roles.filter(module=str(module)).values_list("role", flat=True).first()
    return policy_for_role(role, module)
