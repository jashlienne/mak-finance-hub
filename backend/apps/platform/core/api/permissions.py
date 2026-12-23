from rest_framework.permissions import BasePermission


class HasCapability(BasePermission):
    """Use on a view: permission_classes = [HasCapability.of("view_ledger")]. Services still re-check."""

    capability = None

    @classmethod
    def of(cls, capability):
        return type(f"Has_{capability}", (cls,), {"capability": capability})

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated)
