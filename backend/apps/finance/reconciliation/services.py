from apps.finance.hub.access import Capability
from apps.finance.hub.base import FinanceService


class ReconciliationService(FinanceService):
    """Same service for every provider. On a match it posts the provider's event through PostingEngine."""

    def import_statement(self, provider, text, file_name=""):
        """TODO(server): hash-dedupe -> parse -> engine.run -> save entries -> update lifecycle ->
        PostingEngine.post(rule.event_for(result)) for each matched row, all in one transaction."""
        self._require(Capability.IMPORT_STATEMENT)
        raise NotImplementedError

    def workbench(self, provider, include_archived=False):
        self._require(Capability.RECONCILE)
        raise NotImplementedError

    def archive_reconciled(self, provider):
        self._require(Capability.ARCHIVE_RECONCILED)
        raise NotImplementedError
