"""
State machines are DATA. Each document type declares its states (label + tone) and the legal
moves once; the service enforces them, and scripts/export_contract.py ships the same table to the
frontend so the badge colour, the label and the allowed buttons can never disagree with the server.
"""
from dataclasses import dataclass
from typing import ClassVar, Dict, Tuple

from .exceptions import InvalidStateError
from .registry import Registry

MACHINES: Registry = Registry("state machines")


@dataclass(frozen=True)
class State:
    code: str
    label: str
    tone: str = "neutral"          # good | warn | bad | neutral


class StateMachine:
    key: ClassVar[str]
    states: ClassVar[Tuple[State, ...]]
    transitions: ClassVar[Dict[str, Tuple[str, ...]]]

    @classmethod
    def codes(cls):
        return [s.code for s in cls.states]

    @classmethod
    def can(cls, current: str, target: str) -> bool:
        return target in cls.transitions.get(current, ())

    @classmethod
    def assert_transition(cls, current: str, target: str) -> None:
        if not cls.can(current, target):
            raise InvalidStateError(f"{cls.key}: cannot move from {current} to {target}.")

    @classmethod
    def export(cls) -> dict:
        return {"states": {s.code: {"label": s.label, "tone": s.tone} for s in cls.states},
                "transitions": {k: list(v) for k, v in cls.transitions.items()}}


def machine(cls):
    """Class decorator: registers the machine so the contract export finds it."""
    MACHINES.register(cls.key, cls)
    return cls
