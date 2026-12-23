from apps.finance.hub.access import Capability
from apps.finance.hub.base import FinanceService


class WalletService(FinanceService):
    def balance(self):
        self._require(Capability.VIEW_WALLET)
        raise NotImplementedError       # TODO(server): domain.balance() over WalletTransaction

    def record_top_up(self, *, amount, occurred_on, provider_ref=""):
        """TODO(server): WalletTransaction(+amount) + PostingEngine.post(WalletToppedUp) in one transaction."""
        self._require(Capability.RECORD_WALLET_TOPUP)
        raise NotImplementedError

    def record_usage(self, *, order, cost, occurred_on):
        """Called by Lalamove reconciliation. TODO(server): WalletTransaction(-cost) + post(DeliveryCostConfirmed)."""
        raise NotImplementedError
