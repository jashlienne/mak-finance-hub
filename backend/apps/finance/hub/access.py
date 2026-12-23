"""
Finance access rules. Pure Python. The ONLY place that says what a role may do.
`scripts/export_contract.py` ships this to the frontend as roles.json; nothing is repeated.
"""
from apps.platform.core.enums import Module, Role, StrEnum
from apps.platform.core.policies import CAPABILITY_MAPS


class Capability(StrEnum):
    VIEW_DASHBOARD = "view_dashboard"
    VIEW_PROFIT_AND_CASH = "view_profit_and_cash"
    VIEW_TRANSACTIONS = "view_transactions"
    RECORD_ORDER = "record_order"
    VIEW_LEDGER = "view_ledger"
    POST_LEDGER_ENTRY = "post_ledger_entry"
    CLOSE_PERIOD = "close_period"
    REOPEN_PERIOD = "reopen_period"
    RECONCILE = "reconcile"
    IMPORT_STATEMENT = "import_statement"
    ARCHIVE_RECONCILED = "archive_reconciled"
    VIEW_WALLET = "view_wallet"
    RECORD_WALLET_TOPUP = "record_wallet_topup"
    PREPARE_REFUND = "prepare_refund"
    SUBMIT_FOR_APPROVAL = "submit_for_approval"
    APPROVE = "approve"
    PREPARE_PAYOUT = "prepare_payout"
    RELEASE_PAYOUT = "release_payout"
    CONFIRM_PAYOUT = "confirm_payout"
    REQUEST_BANK_CHANGE = "request_bank_change"
    CONFIRM_BANK_CHANGE = "confirm_bank_change"
    RECORD_EXPENSE = "record_expense"
    VOID_EXPENSE = "void_expense"
    MANAGE_COMMISSION = "manage_commission"
    REVIEW_COMMISSION_STATEMENTS = "review_commission_statements"
    VIEW_TEAM_PERFORMANCE = "view_team_performance"
    VIEW_OWN_COMMISSION = "view_own_commission"
    VIEW_OWN_STATEMENTS = "view_own_statements"
    RUN_OPERATIONAL_REPORTS = "run_operational_reports"
    RUN_PROFIT_REPORTS = "run_profit_reports"
    EXPORT_DATA = "export_data"
    VIEW_AUDIT_LOG = "view_audit_log"
    MANAGE_ALERTS = "manage_alerts"
    MANAGE_SETTINGS = "manage_settings"
    MANAGE_USERS = "manage_users"
    MANAGE_TECHNICAL_SETUP = "manage_technical_setup"


C = Capability

FINANCE_ROLE_CAPABILITIES = {
    Role.SUPERADMIN: frozenset(Capability),
    Role.FINANCE_STAFF: frozenset({
        C.VIEW_DASHBOARD, C.VIEW_TRANSACTIONS, C.VIEW_LEDGER, C.RECONCILE, C.IMPORT_STATEMENT,
        C.ARCHIVE_RECONCILED, C.VIEW_WALLET, C.RECORD_WALLET_TOPUP, C.PREPARE_REFUND,
        C.SUBMIT_FOR_APPROVAL, C.PREPARE_PAYOUT, C.CONFIRM_PAYOUT, C.REQUEST_BANK_CHANGE,
        C.RECORD_EXPENSE, C.RUN_OPERATIONAL_REPORTS,
    }),
    Role.SALES_MANAGER: frozenset({C.VIEW_TEAM_PERFORMANCE, C.REVIEW_COMMISSION_STATEMENTS}),
    Role.SALES_REP: frozenset({C.VIEW_OWN_COMMISSION}),
    Role.PARTNER: frozenset({C.VIEW_OWN_STATEMENTS}),
    Role.AUDITOR: frozenset({C.VIEW_TRANSACTIONS, C.VIEW_LEDGER, C.VIEW_WALLET, C.RUN_OPERATIONAL_REPORTS,
                             C.VIEW_AUDIT_LOG, C.EXPORT_DATA}),
    Role.IT_ADMIN: frozenset({C.MANAGE_TECHNICAL_SETUP}),
    Role.SYSTEM: frozenset({C.POST_LEDGER_ENTRY, C.RECONCILE, C.RECORD_ORDER, C.IMPORT_STATEMENT}),
}

CAPABILITY_MAPS.register(Module.FINANCE, FINANCE_ROLE_CAPABILITIES)
