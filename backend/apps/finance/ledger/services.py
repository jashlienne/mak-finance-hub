from django.db import transaction
from django.utils import timezone

from apps.finance.hub.access import Capability
from apps.finance.hub.base import FinanceService
from apps.platform.core.enums import Module, Role
from apps.platform.core.exceptions import NotFoundError, PeriodClosedError
from apps.platform.core.policies import policy_for_role

from .domain import LineSpec, reverse_lines, validate_lines
from .enums import PeriodStatus
from .models import JournalEntry, JournalLine
from .repositories import AccountRepository, PeriodRepository


class LedgerService(FinanceService):
    def __init__(self, actor, policy=None, accounts=None, periods=None):
        super().__init__(actor, policy)
        self._accounts = accounts or AccountRepository()
        self._periods = periods or PeriodRepository()

    @classmethod
    def as_system(cls):
        """The posting engine acts as the SYSTEM role, so nobody can post free-hand by accident."""
        from apps.platform.accounts.models import User
        system_user, _ = User.objects.get_or_create(username="system", defaults={"email": "system@mak.local"})
        return cls(system_user, policy_for_role(Role.SYSTEM, Module.FINANCE))

    def post_entry(self, *, reference, entry_date, description, lines, source_type, source_id, reverses=None):
        self._require(Capability.POST_LEDGER_ENTRY)
        validate_lines(lines)
        period = self._periods.get_or_open_for(entry_date)
        if not period.is_open:
            raise PeriodClosedError(f"Period {period.year}-{period.month:02d} is closed.")
        accounts = self._accounts.by_codes(l.account_code for l in lines)
        missing = {l.account_code for l in lines} - set(accounts)
        if missing:
            raise NotFoundError(f"Unknown or inactive accounts: {sorted(missing)}")
        with transaction.atomic():
            entry = JournalEntry.objects.create(
                reference=reference, entry_date=entry_date, description=description, period=period,
                source_type=source_type, source_id=str(source_id), posted_by=self._actor, reverses=reverses)
            JournalLine.objects.bulk_create([
                JournalLine(entry=entry, account=accounts[l.account_code], side=l.side, amount=l.amount, memo=l.memo)
                for l in lines])
            self._audit("ledger.post_entry", target=entry, metadata={"reference": reference})
        return entry

    def reverse_entry(self, entry, *, reason, entry_date, reference):
        self._require(Capability.POST_LEDGER_ENTRY)
        original = [LineSpec(l.account.code, l.side, l.amount, l.memo) for l in entry.lines.select_related("account")]
        return self.post_entry(reference=reference, entry_date=entry_date, description=f"Reversal of {entry.reference}: {reason}",
                               lines=reverse_lines(original), source_type="adjustment", source_id=entry.pk, reverses=entry)

    def close_period(self, year, month):
        """TODO(server): refuse while statements are unreconciled; compute P&L into the closing entry."""
        self._require(Capability.CLOSE_PERIOD)
        raise NotImplementedError

    def reopen_period(self, year, month, *, reason):
        self._require(Capability.REOPEN_PERIOD)
        raise NotImplementedError
