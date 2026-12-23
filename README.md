# Mak Finance Hub

`frontend/` Next.js (React + TypeScript) &nbsp;|&nbsp; `backend/` Django 5.2.18 + DRF 3.15.2 + PostgreSQL 17

## 1. See the UI (no server needed)
```bash
cd frontend
cp .env.local.example .env.local      # NEXT_PUBLIC_USE_MOCK=1
npm install
npm run dev                            # http://localhost:3000, use "View as" in the top bar
npm test                               # mock maths must match /contract cases
```

## 2. Check the rules (no database needed)
```bash
cd backend
python3 run_pure_tests.py              # order maths + every posting rule balances
python3 scripts/export_contract.py     # refresh roles.json / statuses.json for the frontend
```

## 3. Run the server (do this last)
```bash
docker compose up -d db                # PostgreSQL 17
cp .env.example .env                   # fill in secrets
cd backend && python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements/dev.txt
python manage.py makemigrations && python manage.py migrate
```
Then set `NEXT_PUBLIC_USE_MOCK=0` in `frontend/.env.local`.

Status: frontend works in mock mode. Backend has pure domain code (orders, ledger rules, reports, approvals, state machines), models, and service skeletons; everything marked `TODO(server)` is yours to fill in. Read `docs/ARCHITECTURE.md` first.
