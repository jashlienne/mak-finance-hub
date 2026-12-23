import unittest
from datetime import date
from decimal import Decimal as D

from apps.finance import events as ev
from apps.finance.ledger.rules import POSTING_RULES
from apps.finance.ledger.domain import validate_lines


class EveryRuleBalances(unittest.TestCase):
    def test_order_recorded(self):
        e = ev.OrderRecorded("1", "MAK-1", date.today(), total=D("40.00"), partner_share=D("27.00"),
                             commission=D("3.00"), platform_fee=D("2.00"), delivery_fee=D("8.00"))
        validate_lines(POSTING_RULES.get("OrderRecorded").lines(e))

    def test_tng_settled(self):
        validate_lines(POSTING_RULES.get("TngSettled").lines(ev.TngSettled("1", "MAK-1", date.today(), gross=D("40.00"), mdr=D("0.48"))))

    def test_wallet_cycle(self):
        validate_lines(POSTING_RULES.get("WalletToppedUp").lines(ev.WalletToppedUp("1", "TOP-1", date.today(), amount=D("200.00"))))
        validate_lines(POSTING_RULES.get("DeliveryCostConfirmed").lines(ev.DeliveryCostConfirmed("1", "MAK-1", date.today(), cost=D("8.00"))))
