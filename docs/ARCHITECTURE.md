# Architecture

```
mak-finance-hub/
  frontend/   Next.js (React, TypeScript, Tailwind). Pages + the /api connection to Django.
  backend/    Django 5.2 + DRF. apps/platform (shared) and apps/finance (this module).
  contract/   Test cases both sides must pass (order maths).
  db/         Postgres roles and ledger lock scripts.
  docs/
```

## Backend layers (a request only goes downward)
API view (thin) -> Service (permission, maker-checker, transaction, audit) -> Domain (pure Python) -> Repository -> Model

## The five continuity rules
1. **One door to the books.** Services announce events (`finance/events.py`). `ledger/rules.py` turns each into journal lines. Nothing else writes the ledger. Every rule is a small class a finance person can read.
2. **Reports read the ledger.** `reports/domain.py` is computed from account totals, so the dashboard cannot disagree with the books.
3. **One registry pattern.** `platform/core/registry.py` backs posting rules, approval handlers, statement providers, gateways, exporters, alerts, invariants and state machines. New feature = new class + one register line.
4. **State machines are data.** Each document declares its states (label, tone) and legal moves. `backend/scripts/export_contract.py` ships them to `frontend/src/modules/finance/generated/`, so badges, labels and buttons always match the server.
5. **Invariants are checked.** `manage.py check_invariants`: trial balance is zero, partner payable equals unpaid shares, wallet equals ledger.

## Money flow (matches the diagram given to the finance person)
| Event | Journal entry |
|---|---|
| Order recorded | Dr TNG clearing; Cr partner payable, commission, platform fee, delivery fee income |
| TNG settled | Dr bank, Dr MDR; Cr TNG clearing |
| Wallet top-up | Dr Lalamove wallet; Cr bank |
| Delivery cost confirmed | Dr delivery cost; Cr Lalamove wallet |
| Payout confirmed by bank | Dr partner payable; Cr bank |
| Refund approved | Dr partner payable, commission, fees; Cr bank (MDR stays a cost) |

## Frontend
- `modules/finance/definition.ts`: the one navigation list.
- `modules/finance/api.ts`: the only place that fetches. Mock mode swaps in `mock/data.ts`.
- `app/api/[...path]/route.ts`: the Next.js connection (browser -> Next -> Django). The browser never sees the backend URL.
- `components/recon/ReconciliationWorkbench.tsx`: one component for every provider (`providers.ts`).
- `components/ui/primitives.tsx`: the UI kit (same look as before). `StatusBadge` reads generated state machines.

## Build order (server last)
1. Run the frontend in mock mode and review the UI.
2. Seed chart of accounts, then implement `ledger` services/repositories and migrate.
3. Order recording + posting, then wallet, then reconciliation (TNG, Lalamove), payouts, approvals, refunds.
4. Auth endpoints (`/auth/me/`), then switch `NEXT_PUBLIC_USE_MOCK=0`.
