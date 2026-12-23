import json
import unittest
from decimal import Decimal
from pathlib import Path

from apps.finance.orders.domain import OrderInput, RateCard, compute_economics
from apps.platform.core.money import Money

CASES = json.loads((Path(__file__).resolve().parents[5] / "contract" / "order_economics_cases.json").read_text())


class SharedContractCases(unittest.TestCase):
    def test_cases(self):
        for c in CASES:
            with self.subTest(c["name"]):
                e = compute_economics(OrderInput(Money(c["food"]), Money(c["platform_fee"]), Money(c["delivery_fee"])),
                                      RateCard(Decimal(c["commission_rate"]), Decimal(c["mdr_rate"])))
                self.assertEqual(str(e.total), c["expect"]["total"])
                self.assertEqual(str(e.commission), c["expect"]["commission"])
                self.assertEqual(str(e.partner_share), c["expect"]["partner_share"])
                self.assertEqual(str(e.estimated_mdr), c["expect"]["mdr"])
