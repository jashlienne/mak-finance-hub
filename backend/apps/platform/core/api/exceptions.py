from rest_framework.response import Response

from apps.platform.core.exceptions import DomainError


def domain_exception_handler(exc, context):
    """The ONLY place a DomainError becomes an HTTP status."""
    if isinstance(exc, DomainError):
        return Response({"detail": str(exc), "code": exc.__class__.__name__}, status=exc.http_status)
    from rest_framework.views import exception_handler
    return exception_handler(exc, context)
