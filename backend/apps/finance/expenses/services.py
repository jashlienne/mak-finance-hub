from apps.finance.approvals.enums import ApprovalKind
from apps.finance.approvals.handlers import register_outcome_handler
from apps.finance.hub.access import Capability
from apps.finance.hub.base import FinanceService


class ExpenseService(FinanceService):
    def record(self, *, expense_date, category, title, amount, payment_method="Corporate Bank", is_recurring=False):
        """Boss records directly (APPROVED); staff submit, ApprovalPolicy may auto-approve small amounts."""
        self._require(Capability.RECORD_EXPENSE)
        raise NotImplementedError

    def void(self, expense_id, *, reason):
        self._require(Capability.VOID_EXPENSE)
        raise NotImplementedError


def _on_expense_decided(request):
    raise NotImplementedError      # TODO(server): APPROVED -> post OPEX journal entry; REJECTED -> VOIDED


register_outcome_handler(ApprovalKind.EXPENSE, _on_expense_decided)
