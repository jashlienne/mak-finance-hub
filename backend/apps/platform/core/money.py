"""Money is a value object, not a loose Decimal. Two decimals, half-up, never float."""
from __future__ import annotations

from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal

from .exceptions import ValidationDomainError

TWO_PLACES = Decimal("0.01")


def to_decimal(value) -> Decimal:
    if isinstance(value, float):
        raise ValidationDomainError("Amounts must be Decimal or str, never float.")
    return Decimal(str(value))


@dataclass(frozen=True, order=True)
class Money:
    amount: Decimal

    def __post_init__(self):
        object.__setattr__(self, "amount", to_decimal(self.amount).quantize(TWO_PLACES, rounding=ROUND_HALF_UP))

    @classmethod
    def zero(cls) -> "Money":
        return cls(Decimal("0"))

    def __add__(self, other: "Money") -> "Money":
        return Money(self.amount + other.amount)

    def __sub__(self, other: "Money") -> "Money":
        return Money(self.amount - other.amount)

    def times(self, rate) -> "Money":
        return Money(self.amount * to_decimal(rate))

    def __bool__(self) -> bool:
        return self.amount != 0

    def __str__(self) -> str:
        return f"{self.amount:.2f}"
