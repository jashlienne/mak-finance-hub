from django.urls import include, path

urlpatterns = [
    path("orders/", include("apps.finance.orders.api.urls")),
    path("partners/", include("apps.finance.partners.api.urls")),
    path("wallet/", include("apps.finance.wallet.api.urls")),
    path("reconciliation/", include("apps.finance.reconciliation.api.urls")),
    path("payouts/", include("apps.finance.payouts.api.urls")),
    path("refunds/", include("apps.finance.refunds.api.urls")),
    path("expenses/", include("apps.finance.expenses.api.urls")),
    path("approvals/", include("apps.finance.approvals.api.urls")),
    path("ledger/", include("apps.finance.ledger.api.urls")),
    path("reports/", include("apps.finance.reports.api.urls")),
]
