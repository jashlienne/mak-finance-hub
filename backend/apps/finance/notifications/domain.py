"""
Alerts (ERPNext 'Notification' idea): small rule classes that look at the books and raise findings.
Run by `manage.py run_alerts` on a schedule (cron / systemd timer). Add an alert = add a class + register it.
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List

from apps.platform.core.registry import Registry

ALERTS: Registry = Registry("alert rules")


@dataclass(frozen=True)
class Finding:
    key: str
    severity: str          # info | warn | critical
    message: str
    link: str = ""         # frontend route, e.g. /finance/wallet


class AlertRule(ABC):
    key: str

    @abstractmethod
    def evaluate(self) -> List[Finding]: ...


class WalletLow(AlertRule):
    key = "wallet.low_balance"

    def evaluate(self):
        raise NotImplementedError      # TODO(server): wallet balance < FINANCE_WALLET_LOW_BALANCE


class SurchargeAlert(AlertRule):
    key = "delivery.surcharge"

    def evaluate(self):
        raise NotImplementedError      # TODO(server): orders with delivery_recon_status == SURCHARGE_ALERT


class StaleUnreconciled(AlertRule):
    key = "recon.stale"

    def evaluate(self):
        raise NotImplementedError      # TODO(server): TNG / Lalamove rows unreconciled for more than N days


for _cls in (WalletLow, SurchargeAlert, StaleUnreconciled):
    ALERTS.register(_cls.key, _cls())
