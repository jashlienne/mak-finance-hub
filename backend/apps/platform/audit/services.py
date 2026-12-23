from .models import AuditLog


class AuditService:
    def record(self, *, actor, action, target=None, metadata=None, outcome="success"):
        return AuditLog.objects.create(
            actor=actor, action=action, outcome=outcome, metadata=metadata or {},
            target_type=target.__class__.__name__ if target is not None else "",
            target_id=str(getattr(target, "pk", "")) if target is not None else "",
        )
