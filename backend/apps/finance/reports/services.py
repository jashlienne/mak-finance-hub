from apps.finance.hub.access import Capability
from apps.finance.hub.base import FinanceService
from apps.finance.ledger.repositories import JournalRepository

from .domain import summarize, visible_summary


class ReportService(FinanceService):
    def __init__(self, actor, policy=None, journal=None):
        super().__init__(actor, policy)
        self._journal = journal or JournalRepository()

    def summary(self, start=None, end=None) -> dict:
        self._require(Capability.VIEW_DASHBOARD)
        totals = self._journal.totals_by_account(start, end)
        return visible_summary(summarize(totals), self._can(Capability.VIEW_PROFIT_AND_CASH))
