# Bug report

| ID | Description | Steps to reproduce | Found by | Status | Fix / commit |
|---|---|---|---|---|---|
| BUG-001 | The Vite instance at port 5173 intermittently remained in Loading during API-backed flows in earlier 5 Dec checks; also opening `http://127.0.0.1:5173` instead of `http://localhost:5173` triggers a CORS preflight block against default `CORS_ORIGINS=["http://localhost:5173"]`. | Earlier 5 Dec checks on `http://localhost:5173/menu` remained on Loading. On 14 Dec, `http://localhost:5173/` loaded all 82 dishes and 19 categories cleanly against FastAPI `:8000` with 0 console errors, whereas `http://127.0.0.1:5173/` hit CORS preflight failure. | Ahmed Emad | fixed / mitigated | 15s request timeout in `client/src/services/api.js` + verified live startup on `http://localhost:5173` (matches `run_velora.bat` and default `CORS_ORIGINS`). |
| BUG-002 | FastAPI `POST /auth/login` and `/auth/register` rejected seeded `.test` demo accounts (`customer1@example.test`, `admin@restaurant.test`) with HTTP 422 because Pydantic `EmailStr` rejects reserved `.test` TLDs by default. | Open `/login` in real mode (`VITE_API_MODE=real`) and sign in with `customer1@example.test` / `Test@123`. | Live Defense Audit (14 Dec 2026) | fixed | Updated `server/app/schemas.py` (`AppEmail` with `email_validator` `test_environment=True`), added `test_seeded_test_domain_accounts_can_register_and_login` in `server/tests/test_api.py` (46/46 passing), and verified live login for both Customer and Admin. |

Status values: open, in progress, fixed, won't fix.
