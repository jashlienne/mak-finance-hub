"""Pure payout rules and the batch lifecycle. Release does NOT mean paid: the bank statement confirms it."""
from dataclasses import dataclass
from decimal import Decimal
from typing import Optional

from apps.platform.core.state import State, StateMachine, machine


@machine
class PayoutBatchStatus(StateMachine):
    key = "payout.batch"
    states = (State("DRAFT", "Draft"), State("SUBMITTED", "Waiting approval", "warn"), State("APPROVED", "Approved", "good"),
              State("REJECTED", "Rejected", "bad"), State("EXPORTED", "Sent to bank", "warn"), State("CONFIRMED", "Paid and confirmed", "good"))
    transitions = {"DRAFT": ("SUBMITTED",), "SUBMITTED": ("APPROVED", "REJECTED", "DRAFT"), "APPROVED": ("EXPORTED",),
                   "EXPORTED": ("CONFIRMED",)}


@dataclass(frozen=True)
class PayoutLineView:
    payee: str
    net: Decimal
    bank_verified: bool
    bank_on_hold: bool


def hold_reason(*, net: Decimal, bank_verified: bool, bank_on_hold: bool) -> Optional[str]:
    """Why money must NOT go out yet. None means fine to pay."""
    if net <= 0:
        return "Net amount is not positive"      # e.g. refunds exceed the partner share
    if not bank_verified:
        return "No verified bank details"
    if bank_on_hold:
        return "Bank details recently changed"
    return None
