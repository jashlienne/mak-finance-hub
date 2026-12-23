from apps.finance.hub.access import Capability
from apps.finance.hub.base import FinanceService


class ApprovalService(FinanceService):
    """submit(kind, target, amount) applies ApprovalPolicy (may auto-approve), decide() enforces maker-checker."""

    def submit(self, *, kind, target, amount, note=""):
        self._require(Capability.SUBMIT_FOR_APPROVAL)
        raise NotImplementedError      # TODO(server)

    def pending(self):
        self._require(Capability.APPROVE)
        raise NotImplementedError      # feeds the Approvals page

    def decide(self, request_id, *, decision, note=""):
        self._require(Capability.APPROVE)
        raise NotImplementedError      # TODO(server): lock row -> ensure pending -> maker-checker -> decision row -> dispatch_outcome
