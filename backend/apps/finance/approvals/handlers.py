"""Each module registers what happens after a decision. Approvals never import refunds / payouts / expenses."""
from typing import Callable

from apps.platform.core.registry import Registry

OUTCOME_HANDLERS: Registry[Callable] = Registry("approval outcome handlers")


def register_outcome_handler(kind, handler: Callable) -> None:
    OUTCOME_HANDLERS.register(kind, handler)


def dispatch_outcome(request) -> None:
    handler = OUTCOME_HANDLERS.find(request.kind)
    if handler:
        handler(request)
