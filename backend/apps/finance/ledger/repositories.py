from apps.platform.core.repositories import BaseRepository

from .models import Account, JournalEntry, Period


class AccountRepository(BaseRepository[Account]):
    model = Account

    def by_codes(self, codes):
        return {a.code: a for a in Account.objects.filter(code__in=set(codes), is_active=True)}


class PeriodRepository(BaseRepository[Period]):
    model = Period

    def get_or_open_for(self, d):
        period, _ = Period.objects.get_or_create(year=d.year, month=d.month)
        return period


class JournalRepository(BaseRepository[JournalEntry]):
    model = JournalEntry

    def totals_by_account(self, start=None, end=None):
        """TODO(server): {account_code: AccountTotals(debit, credit)} for reports and invariants."""
        raise NotImplementedError
