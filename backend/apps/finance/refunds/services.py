from apps.finance.approvals.enums import ApprovalKind
from apps.finance.approvals.handlers import register_outcome_handler
from apps.finance.hub.access import Capability
from apps.finance.hub.base import FinanceService


class RefundService(FinanceService):
    def prepare_and_submit(self, *, order, amount, reason):
        self._require(Capability.PREPARE_REFUND)
        raise NotImplementedError


def _on_refund_decided(request):
    """TODO(server): APPROVED -> split_refund -> OrderLifecycle.status -> reduce unpaid partner share /
    create negative payout line -> PostingEngine.post(RefundApproved)."""
    raise NotImplementedError


register_outcome_handler(ApprovalKind.REFUND, _on_refund_decided)
