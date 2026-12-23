"""Sales commission. Deals come from CRM through a read-only DealSource, never by copying CRM tables."""
from abc import ABC, abstractmethod
from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal

from apps.platform.core.exceptions import ValidationDomainError


@dataclass(frozen=True)
class Tier:
    min_attainment_pct: Decimal
    rate_pct: Decimal
    bonus: Decimal = Decimal("0")


class DealSource(ABC):
    @abstractmethod
    def won_deals(self, rep_id, start, end): ...


def calculate_commission(sales: Decimal, target: Decimal, tiers, clawbacks: Decimal = Decimal("0")):
    if target <= 0:
        raise ValidationDomainError("Target must be more than zero.")
    attainment = (sales / target * 100).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    eligible = [t for t in tiers if attainment >= t.min_attainment_pct]
    if not eligible:
        return attainment, Decimal("0.00")
    tier = max(eligible, key=lambda t: t.min_attainment_pct)
    gross = sales * tier.rate_pct / 100 + tier.bonus
    return attainment, max(gross - clawbacks, Decimal("0")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
