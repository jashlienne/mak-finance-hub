"""
ONE engine, many providers. A provider is a kit: parser + rule. TNG, Lalamove and (later) the bank
differ only in those two classes. Adding a provider never touches the engine or the workbench UI.
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from typing import ClassVar, Dict, List, Optional

from apps.platform.core.registry import Registry
from apps.platform.core.state import State, StateMachine, machine

PROVIDERS: Registry = Registry("statement providers")


@dataclass(frozen=True)
class StatementLine:
    external_id: str
    order_ref: str
    occurred_on: date
    amount: Decimal
    fee: Decimal = Decimal("0")
    details: Dict = field(default_factory=dict)


@dataclass(frozen=True)
class OrderView:
    order_ref: str
    total_amount: Decimal
    customer_delivery_fee: Decimal


@dataclass(frozen=True)
class MatchResult:
    line: StatementLine
    matched: bool
    status: str
    expected_amount: Optional[Decimal] = None
    variance: Optional[Decimal] = None
    strategy: str = "exact"
    confidence: Decimal = Decimal("1.0")


class StatementParser(ABC):
    @abstractmethod
    def parse(self, text: str) -> List[StatementLine]: ...


class MatchStrategy(ABC):
    """Pluggable matching. Exact first; fuzzy (amount + date window) can be added without touching the engine."""
    name: ClassVar[str]

    @abstractmethod
    def match(self, line: StatementLine, orders: Dict[str, OrderView]) -> Optional[OrderView]: ...


class ExactRefStrategy(MatchStrategy):
    name = "exact"

    def match(self, line, orders):
        return orders.get(line.order_ref)


class ProviderRule(ABC):
    """What 'correct' means for this provider, and what to update on the order when it matches."""
    provider: ClassVar[str]
    archivable: ClassVar[tuple] = ()

    @abstractmethod
    def expected(self, order: OrderView) -> Decimal: ...

    @abstractmethod
    def status_for(self, line: StatementLine, expected: Decimal) -> str: ...

    @abstractmethod
    def lifecycle_updates(self, result: MatchResult) -> dict: ...

    @abstractmethod
    def event_for(self, result: MatchResult):
        """The FinanceEvent to post when a row matches (TngSettled / DeliveryCostConfirmed)."""


@dataclass(frozen=True)
class ProviderKit:
    provider: str
    parser: StatementParser
    rule: ProviderRule
    strategies: tuple = (ExactRefStrategy(),)


class ReconciliationEngine:
    def __init__(self, kit: ProviderKit):
        self._kit = kit

    def run(self, orders: List[OrderView], lines: List[StatementLine]) -> List[MatchResult]:
        by_ref = {o.order_ref: o for o in orders}
        results = []
        for line in lines:
            order = next((m for s in self._kit.strategies if (m := s.match(line, by_ref))), None)
            if order is None:
                results.append(MatchResult(line, False, "UNMATCHED_IN_DB"))
                continue
            expected = self._kit.rule.expected(order)
            results.append(MatchResult(line, True, self._kit.rule.status_for(line, expected), expected, line.amount - expected))
        return results


@machine
class ReconEntryStatus(StateMachine):
    key = "recon.entry"
    states = (State("MATCHED", "Matched", "good"), State("MATCHED_PROFITABLE", "Profitable", "good"),
              State("MATCHED_SUBSIDIZED", "Subsidised", "warn"), State("AMOUNT_MISMATCH", "Amount mismatch", "bad"),
              State("SURCHARGE_ALERT", "Surcharge alert", "bad"), State("UNMATCHED_IN_DB", "Not in our orders", "bad"))
    transitions = {}
