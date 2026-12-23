"""
Backend -> frontend contract. Run after changing access.py or any state machine:
    python backend/scripts/export_contract.py
Writes frontend/src/modules/finance/generated/{roles.json,statuses.json}. Pure Python: no database needed.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "backend"))

from apps.finance.hub.access import FINANCE_ROLE_CAPABILITIES  # noqa: E402
from apps.platform.core.state import MACHINES  # noqa: E402

import apps.finance.approvals.domain  # noqa: E402,F401  (importing registers the machines)
import apps.finance.expenses.domain  # noqa: E402,F401
import apps.finance.orders.domain  # noqa: E402,F401
import apps.finance.payouts.domain  # noqa: E402,F401
import apps.finance.reconciliation.domain  # noqa: E402,F401
import apps.finance.refunds.domain  # noqa: E402,F401

OUT = ROOT / "frontend" / "src" / "modules" / "finance" / "generated"
OUT.mkdir(parents=True, exist_ok=True)

(OUT / "roles.json").write_text(json.dumps(
    {str(role): sorted(str(c) for c in caps) for role, caps in FINANCE_ROLE_CAPABILITIES.items()}, indent=2) + "\n")
(OUT / "statuses.json").write_text(json.dumps({m.key: m.export() for m in MACHINES}, indent=2) + "\n")
print(f"Wrote {OUT}")
