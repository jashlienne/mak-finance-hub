from django.core.management.base import BaseCommand

from apps.finance.notifications.domain import ALERTS


class Command(BaseCommand):
    help = "Evaluate every registered alert rule and store new findings."

    def handle(self, *args, **options):
        for rule in ALERTS:
            for f in rule.evaluate():
                self.stdout.write(f"[{f.severity}] {f.key}: {f.message}")   # TODO(server): upsert AlertEvent
