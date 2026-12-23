from django.core.management.base import BaseCommand

from apps.finance.hub.invariants import INVARIANTS


class Command(BaseCommand):
    help = "Run every registered invariant and print failures."

    def handle(self, *args, **options):
        failed = 0
        for inv in INVARIANTS:
            result = inv.check()
            self.stdout.write(f"{'OK  ' if result.ok else 'FAIL'} {result.key} {result.detail}")
            failed += 0 if result.ok else 1
        raise SystemExit(1 if failed else 0)
