"""
Approval rules: maker-checker plus amount thresholds (the ERPNext "workflow condition" idea).
Thresholds are data, so the boss changes them in Settings instead of a developer changing code.
"""
from dataclasses import dataclass
from decimal import Decimal
from typing import Optional, Sequence

from apps.platform.core.exceptions import MakerCheckerViolation
from apps.platform.core.state import State, StateMachine, machine


@dataclass(frozen=True)
class Threshold:
    kind: str
    up_to: Optional[Decimal]          # None = no upper limit
    auto_approve: bool = False        # small expenses can skip the queue
    levels: int = 1


class ApprovalPolicy:
    def __init__(self, thresholds: Sequence[Threshold]):
        self._by_kind = {}
        for t in thresholds:
            self._by_kind.setdefault(t.kind, []).append(t)

    def rule_for(self, kind: str, amount: Decimal) -> Threshold:
        rows = sorted(self._by_kind.get(kind, [Threshold(kind, None)]), key=lambda t: (t.up_to is None, t.up_to or 0))
        return next((t for t in rows if t.up_to is None or amount <= t.up_to), rows[-1])


def assert_maker_checker(maker_id, checker_id):
    if str(maker_id) == str(checker_id):
        raise MakerCheckerViolation("You cannot approve something you prepared.")


@machine
class ApprovalStatus(StateMachine):
    key = "approval"
    states = (State("PENDING", "Waiting approval", "warn"), State("APPROVED", "Approved", "good"),
              State("REJECTED", "Rejected", "bad"), State("RETURNED", "Returned for changes", "neutral"))
    transitions = {"PENDING": ("APPROVED", "REJECTED", "RETURNED"), "RETURNED": ("PENDING",)}
