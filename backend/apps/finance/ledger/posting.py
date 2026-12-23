"""PostingEngine: the single door from business events to the books."""
from apps.platform.core.enums import Role

from . import rules  # noqa: F401  (importing registers every rule)
from .rules import POSTING_RULES
from .services import LedgerService


class PostingEngine:
    def __init__(self, ledger: LedgerService = None):
        self._ledger = ledger or LedgerService.as_system()

    def post(self, event):
        """Idempotent: the same (source_type, source_id, event class) is only ever posted once."""
        rule = POSTING_RULES.get(type(event).__name__)
        return self._ledger.post_entry(
            reference=f"JE-{event.reference}-{type(event).__name__}", entry_date=event.entry_date,
            description=rule.description(event), lines=rule.lines(event),
            source_type=event.source_type, source_id=event.source_id,
        )
