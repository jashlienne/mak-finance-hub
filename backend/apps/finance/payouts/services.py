from apps.finance.approvals.enums import ApprovalKind
from apps.finance.approvals.handlers import register_outcome_handler
from apps.finance.hub.access import Capability
from apps.finance.hub.base import FinanceService


class PayoutService(FinanceService):
    def partner_payables(self):
        self._require(Capability.VIEW_TRANSACTIONS)
        raise NotImplementedError

    def create_batch_from_unpaid(self):          # UNPAID -> BATCHED on orders; refunds are netted off here
        self._require(Capability.PREPARE_PAYOUT)
        raise NotImplementedError

    def submit_for_approval(self, batch):        # DRAFT -> SUBMITTED
        self._require(Capability.PREPARE_PAYOUT)
        raise NotImplementedError

    def release(self, batch):                    # APPROVED -> EXPORTED; exporter renders the bank file; no ledger entry yet
        self._require(Capability.RELEASE_PAYOUT)
        raise NotImplementedError

    def confirm_from_bank(self, batch):          # EXPORTED -> CONFIRMED; orders -> PAID; PostingEngine.post(PayoutReleased)
        self._require(Capability.CONFIRM_PAYOUT)
        raise NotImplementedError


def _on_payout_decided(request):
    raise NotImplementedError                    # APPROVED -> batch.APPROVED, REJECTED -> batch.REJECTED (via PayoutBatchStatus)


register_outcome_handler(ApprovalKind.PAYOUT_BATCH, _on_payout_decided)
