"""One exception tree. The API layer maps each class to an HTTP status in exactly one place."""


class DomainError(Exception):
    http_status = 400


class ValidationDomainError(DomainError):
    http_status = 400


class NotFoundError(DomainError):
    http_status = 404


class PermissionDeniedError(DomainError):
    http_status = 403


class InvalidStateError(DomainError):
    http_status = 409


class MakerCheckerViolation(PermissionDeniedError):
    pass


class UnbalancedEntryError(ValidationDomainError):
    pass


class PeriodClosedError(InvalidStateError):
    pass
