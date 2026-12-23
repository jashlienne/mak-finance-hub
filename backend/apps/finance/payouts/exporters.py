from abc import ABC, abstractmethod

from apps.platform.core.registry import Registry

EXPORTERS: Registry = Registry("payout exporters")


class PayoutExporter(ABC):
    key: str

    @abstractmethod
    def render(self, batch) -> str:
        """Bank-upload file. Must neutralise spreadsheet formulas in names."""


class GenericCsvExporter(PayoutExporter):
    key = "generic_csv"

    def render(self, batch) -> str:
        raise NotImplementedError


EXPORTERS.register("generic_csv", GenericCsvExporter())
