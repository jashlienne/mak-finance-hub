"""The chart of accounts, in code. Seeded by `manage.py seed_chart`. Rules reference these constants, never raw strings."""
from dataclasses import dataclass

from .enums import AccountType


@dataclass(frozen=True)
class AccountSpec:
    code: str
    name: str
    type: AccountType


class Acc:
    BANK = AccountSpec("1000", "Bank", AccountType.ASSET)
    TNG_CLEARING = AccountSpec("1100", "TNG clearing (owed to us by TNG)", AccountType.ASSET)
    LALAMOVE_WALLET = AccountSpec("1200", "Lalamove prepaid wallet", AccountType.ASSET)
    PARTNER_PAYABLE = AccountSpec("2000", "Partner payable (chefs / merchants)", AccountType.LIABILITY)
    COMMISSION = AccountSpec("4000", "Commission revenue", AccountType.REVENUE)
    PLATFORM_FEE = AccountSpec("4100", "Platform fee revenue", AccountType.REVENUE)
    DELIVERY_FEE = AccountSpec("4200", "Delivery fee revenue", AccountType.REVENUE)
    DELIVERY_COST = AccountSpec("5000", "Delivery cost (Lalamove)", AccountType.EXPENSE)
    TNG_MDR = AccountSpec("5100", "TNG MDR (gateway fee)", AccountType.EXPENSE)
    OPEX = AccountSpec("6000", "Operating expenses", AccountType.EXPENSE)


CHART = [v for k, v in vars(Acc).items() if isinstance(v, AccountSpec)]
