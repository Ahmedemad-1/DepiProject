# Server (backend + database)

**Owner:** Ahmed Emad. **Stack:** Python + FastAPI + SQLite + SQLAlchemy.

The frontend can use either the real API or the mock API:
`server/mock/db.json` served by json-server (see the frontend steps in the root `README.md`).

## The contract
The real backend retains the mock data's camelCase fields. The frontend selects it with
`VITE_API_MODE=real` and uses the endpoint differences documented in `docs/api.md`.

## Run the backend locally

Requirements: Python 3.10 or newer.

### Windows PowerShell

```powershell
cd server
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python seed.py
uvicorn app.main:app --reload
```

### macOS / Linux

```bash
cd server
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
python seed.py
uvicorn app.main:app --reload
```

The API runs at `http://localhost:8000`; interactive documentation is at
`http://localhost:8000/docs`. Keep the server terminal open. `seed.py` upserts the mock
records and hashes demo passwords; it does not clear unrelated rows. Do not commit `.env`
or the generated SQLite database.

To keep using json-server, follow the frontend steps in the root `README.md`. For FastAPI,
set `VITE_API_MODE=real` and `VITE_API_URL=http://localhost:8000` in `client/.env`.

## Files
```
server/
├── mock/db.json            mock database for json-server (82 dishes, demo users, sample orders)
├── schema.sql              relational schema (SQLite)
├── seed.py                 loads mock/db.json into the real database (hash the passwords!)
├── requirements.txt        Python packages used by the backend
├── .env.example            settings template (copy to .env)
├── app/
│   ├── main.py             FastAPI app, CORS, routers
│   ├── config.py           environment settings
│   ├── database.py         engine and sessions
│   ├── models.py           database models (match schema.sql)
│   ├── schemas.py          request/response models
│   ├── security.py         password hashing + JWT
│   ├── deps.py             current user + admin check
│   └── routers/            auth, categories, menu, orders, reservations, settings
└── tests/test_api.py       automated API tests (optional)
```

## Implemented backend features
- SQLite models and idempotent seed data import with hashed passwords.
- JWT registration/login and role checks for admin routes.
- Public category, settings, and menu reads; admin menu management.
- Server-priced pickup orders with ownership checks and status transitions.
- Reservations with date, hours, party-size, duplicate, and access checks.
- FastAPI interactive docs at `/docs`.

## Backend release checklist (reviewed 5 Dec 2026)
- [ ] Replace the known development fallback in `app/config.py` with a required, high-entropy `SECRET_KEY` before deployment. Keep the real value in an uncommitted environment file or the host's secret settings.
- [ ] Set `CORS_ORIGINS` to the deployed frontend origin; the current default only allows `http://localhost:5173`.
- [ ] Deploy SQLite on persistent storage and verify that data survives a restart/redeploy; document a backup and restore procedure.
- [ ] Install the listed requirements in an isolated Python environment, pin versions after verification, and run `python -m pytest -q` from `server/`.
- [ ] Add API coverage for admin order-status transitions, admin menu update/delete and role rejection, reservation ownership/admin status changes, and seed reruns.
- [ ] Keep `schema.sql` aligned with the SQLAlchemy models whenever either changes.

The automated API suite currently contains 13 tests. In the audit environment,
`python -m pytest -q` could not collect them because FastAPI is not installed; no backend
test result is claimed until the suite runs successfully.

## Demo-data warning
Passwords in `mock/db.json` are plain text on purpose (mock API only). The real backend must store hashes.
