"""Runs the pure-Python rule tests (no Django, no database): python run_pure_tests.py"""
import sys
import unittest

MODULES = [
    "apps.finance.orders.tests.test_domain",
    "apps.finance.ledger.tests.test_rules",
]

if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromNames(MODULES)
    sys.exit(0 if unittest.TextTestRunner(verbosity=1).run(suite).wasSuccessful() else 1)
