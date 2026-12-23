"""
Reports read the LEDGER, not the order table, so the dashboard and the books cannot disagree.
Pure Python: input is {account_code: AccountTotals}, output is the summary + the four-column waterfall.
"""
from dataclasses import asdict, dataclass
from decimal import ROUND_HALF_UP, Decimal
from typing import Dict

ZERO = Decimal("0.00")


@dataclass(frozen=True)
class AccountTotals:
    debit: Decimal = ZERO
    credit: Decimal = ZERO

    @property
    def net_debit(self) -> Decimal:
        return self.debit - self.credit

    @property
    def net_credit(self) -> Decimal:
        return self.credit - self.debit


@dataclass(frozen=True)
class Summary:
    gross_merchandise_value: Decimal
    platform_fees: Decimal
    customer_delivery_fees: Decimal
    commission_earned: Decimal
    partner_payables: Decimal
    delivery_cost: Decimal
    delivery_margin: Decimal
    tng_mdr_total: Decimal
    opex_total: Decimal
    platform_revenue: Decimal      # commission + platform fees
    gross_retained: Decimal        # platform revenue + delivery margin
    net_profit: Decimal            # gross retained - MDR - OPEX
    net_margin_pct: Decimal
    wallet_balance: Decimal

    def as_dict(self):
        return asdict(self)


PROFIT_ONLY = ("commission_earned", "delivery_margin", "platform_revenue", "gross_retained", "net_profit", "net_margin_pct")


def summarize(t: Dict[str, AccountTotals]) -> Summary:
    g = lambda code: t.get(code, AccountTotals())
    gmv = g("1100").debit
    commission, fees, dfees = g("4000").net_credit, g("4100").net_credit, g("4200").net_credit
    cost, mdr, opex = g("5000").net_debit, g("5100").net_debit, g("6000").net_debit
    margin = dfees - cost
    revenue = commission + fees
    retained = revenue + margin
    net = retained - mdr - opex
    pct = (net / gmv * 100).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP) if gmv > 0 else Decimal("0.0")
    return Summary(gmv, fees, dfees, commission, g("2000").credit, cost, margin, mdr, opex, revenue, retained, net, pct,
                   g("1200").net_debit)


def build_waterfall(s: Summary):
    """Labels live here once; the frontend only renders them."""
    row = lambda label, value: {"label": label, "value": value}
    return [
        {"id": "inflow", "title": "1. Inflow from TNG", "profit_only": False,
         "rows": [row("Platform fee", s.platform_fees), row("Delivery paid", s.customer_delivery_fees)],
         "total": row("Gross total", s.gross_merchandise_value)},
        {"id": "take", "title": "2. Mak-Online take", "profit_only": True,
         "rows": [row("Food commission", s.commission_earned), row("Platform fee", s.platform_fees), row("Delivery margin", s.delivery_margin)],
         "total": row("Net platform revenue", s.gross_retained)},
        {"id": "outflows", "title": "3. Partner outflows", "profit_only": False,
         "rows": [row("Partner share", s.partner_payables), row("Delivery (Lalamove)", s.delivery_cost), row("TNG MDR", s.tng_mdr_total)],
         "total": row("External outflows", s.partner_payables + s.delivery_cost + s.tng_mdr_total)},
        {"id": "profit", "title": "4. Operating profit", "profit_only": True,
         "rows": [row("Gross retained", s.gross_retained), row("Operating expenses", -s.opex_total), row("TNG MDR", -s.tng_mdr_total)],
         "total": row("Net profit", s.net_profit)},
    ]


def visible_summary(s: Summary, can_profit: bool) -> dict:
    """The server removes profit fields; the browser never decides what a viewer may see."""
    totals, waterfall = s.as_dict(), build_waterfall(s)
    if not can_profit:
        totals = {k: v for k, v in totals.items() if k not in PROFIT_ONLY}
        waterfall = [w for w in waterfall if not w["profit_only"]]
    return {"totals": totals, "waterfall": waterfall}
