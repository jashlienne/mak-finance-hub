from .policies import Policy, policy_for


class BaseService:
    """
    Every business service in every module extends this (via FinanceService etc.).
    Rule: call `_require()` BEFORE `transaction.atomic()` so a blocked-attempt audit row is not rolled back.
    """

    module = None

    def __init__(self, actor, policy: Policy = None):
        self._actor = actor
        self._policy = policy or policy_for(actor, self.module)

    def _can(self, capability) -> bool:
        return self._policy.can(capability)

    def _require(self, capability) -> None:
        from .exceptions import PermissionDeniedError
        try:
            self._policy.require(capability)
        except PermissionDeniedError:
            self._audit("permission_denied", metadata={"capability": str(capability)}, outcome="blocked")
            raise

    def _audit(self, action, target=None, metadata=None, outcome="success") -> None:
        from apps.platform.audit.services import AuditService
        AuditService().record(actor=self._actor, action=action, target=target,
                              metadata={"module": str(self.module or ""), **(metadata or {})}, outcome=outcome)
