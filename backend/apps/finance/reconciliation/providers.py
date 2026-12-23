"""Register every provider here. The UI needs one matching entry in frontend/src/modules/finance/providers.ts."""
from .domain import PROVIDERS

# TODO(server):
#   PROVIDERS.register("tng", ProviderKit("tng", TngCsvParser(), TngRule()))             # -> TngSettled event
#   PROVIDERS.register("lalamove", ProviderKit("lalamove", LalamoveParser(), LalamoveRule()))  # -> DeliveryCostConfirmed
#   PROVIDERS.register("bank", ProviderKit("bank", BankParser(), BankPayoutRule()))      # confirms payouts
