from abc import ABC, abstractmethod

from apps.platform.core.registry import Registry

GATEWAYS: Registry = Registry("payment gateways")


class PaymentGateway(ABC):
    key: str

    @abstractmethod
    def verify_webhook(self, headers: dict, body: bytes) -> dict:
        """Return the parsed event or raise. TODO(server): signature check."""


class TngGateway(PaymentGateway):
    key = "tng"

    def verify_webhook(self, headers, body):
        raise NotImplementedError


GATEWAYS.register("tng", TngGateway())
