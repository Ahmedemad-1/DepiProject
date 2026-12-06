<!--
FILE      : docs/testing/test-plan.md
DEPI ITEM : Testing & QA - Test Cases & Test Plan
OWNER     : Shorouk (suggested - change if the team reassigns)
DUE       : 4 Dec 2026
WHAT TO DO:
  1. Run every case on the finished site and fill in the Result and Tester columns (pass / fail + date).
  2. Add cases for any feature you add.
  3. Log every failure in bug-report.md.
Delete this comment block when the file is done.
-->

# Test plan (manual)

## Execution record (5–6 Dec 2026)

- 6 Dec 2026: `tzdata==2026.6` was added for Windows systems without an OS IANA database. The backend now applies `Africa/Cairo` to naive pickup times and reservation date checks independently of the host timezone. From `server/`, `.venv/Scripts/python.exe -m pytest -q` passed: 45 tests, one Starlette/httpx deprecation warning.

- The existing Vite instance at `localhost:5173` remained in Loading after a wrong-login attempt and its menu did not resolve, even though Chrome loaded all three mock API resources directly. An isolated Vite instance at `127.0.0.1:5174` with `VITE_API_MODE=mock` and `VITE_API_URL=http://localhost:3001` loaded and completed the checks below. The cause of the original instance's behavior has not been isolated (see BUG-001).
- Reproduced on 5 Dec 2026: opening `http://localhost:5173/menu` continued to show Loading, and returning to `/login` also showed Loading. Chrome could load `http://localhost:3001/categories` (19 categories). The running Vite process's effective API mode and URL remain unverified, so BUG-001 stays open.
- Rechecked on 5 Dec 2026 in the existing Chrome tab: `/menu` again remained on Loading. This confirms BUG-001 still reproduces; it does not establish the cause or complete any data-dependent acceptance case.
- Added a 15-second timeout to the shared frontend API request helper so stalled requests surface the existing error/retry state. The production build and lint pass; the timeout's error state has not been verified in the affected browser runtime, and the prior port-5173 Loading cause remains undetermined.
- Earlier T10 observation on 5 Dec 2026: Chrome's accessibility tree showed `/menu` rendering 82 dishes at a responsive width of 469px, but browser control switched away before overflow could be measured. This was resolved by the later T10 measurement: at 470 CSS px, the document scroll width equaled the viewport width.
- Earlier backend startup check on 5 Dec 2026: `seed.py` completed against an isolated temporary SQLite database (19 categories, 82 menu items, 4 users, 4 orders, 8 order items, 3 reservations) and Uvicorn logged application startup complete. The first command-run server was not reachable from Chrome. T13 later verified the real-mode frontend against a local FastAPI process: `/menu` and `/categories` returned HTTP 200 and all 82 dishes rendered. No project `.env` or signing key was changed.
- Browser checks completed against the isolated mock instance: T1 search, T2 category plus vegetarian filtering, T3 size/extras and cart price, T4 cart persistence after reload, T5 logged-out checkout redirect, and T11 invalid-login feedback. T9 was previously verified on the existing instance.
- `server/.venv/Scripts/python.exe -m pytest -q` passed after the FastAPI lifespan, request validation, and pickup/reservation time validation updates: 45 tests passed with one Starlette/httpx deprecation warning. Dedicated tests verify required names are nonblank, invalid phone formats and duplicate case-insensitive extra names are rejected, card numbers/security codes are rejected inside nested payment objects, past and out-of-hours pickup requests are rejected, reservation times must use local `HH:MM`, same-day past reservations are rejected using the Cairo clock, party sizes 1 and 10 are accepted while 0, 11, and 12 are rejected, application startup creates all seven database tables, and `schema.sql` matches model tables/columns, foreign keys, check constraints, and named indexes.
- The API suite also covers server-computed order prices, unavailable/unsupported items, card-data rejection, ownership and role checks, order status transitions, menu permissions, reservation date/time/duplicate rules, and idempotent seeding. These API checks do not replace the unrun browser cases T6–T8.
- Cart and Reservation are implemented; T7 still needs browser verification with a customer account.
- Supporting checks (not acceptance tests): `npm run build` passed; `npm run lint` exited successfully with 14 warnings; `npm run format:check` failed on six files; `python -m compileall -q app seed.py tests` passed.

The table distinguishes unrun tests from failures. Re-run and fill in the Tester column when
the dependencies and browser checks are available. Record only verified application bugs in
`bug-report.md`.

| # | Scenario | Expected result | Result | Tester |
|---|---|---|---|---|
| T1 | Search for a dish by name | Only matching dishes appear | Pass (5 Dec 2026): searching `Koshary` showed one matching dish | Ahmed Emad |
| T2 | Filter by category and vegetarian | Only matching dishes appear | Pass (5 Dec 2026): Egyptian Classics returned 11 dishes; vegetarian reduced to 2 | Ahmed Emad |
| T3 | Add a dish with size and extras | Shows in the cart with the correct price | Pass (5 Dec 2026): Koshary large + Extra Fried Onions appeared in cart at $1.54 | Ahmed Emad |
| T4 | Refresh the page with a full cart | Cart stays the same | Pass (5 Dec 2026): Koshary large + Extra Fried Onions and $1.54 total remained after reload | Ahmed Emad |
| T5 | Open /checkout while logged out | Redirected to the login page | Pass (5 Dec 2026): isolated mock app redirected to `/login` | Ahmed Emad |
| T6 | Pay with a card number ending in 0000 | Rejection message, no order created | Not run: a customer account is needed to reach checkout | |
| T7 | Reserve with a past date or 12 people | Error message, reservation not sent | Not run: reservation route requires a customer account | |
| T8 | Admin changes an order status | Customer sees the new status | Not run: admin account and corresponding customer session needed | |
| T9 | A normal user opens /admin | Blocked and redirected | Pass (5 Dec 2026): signed-in customer redirected to Home | Ahmed Emad |
| T10 | Open the site on a phone | Layout fine, no horizontal scrolling | Pass (5 Dec 2026): at a 470 CSS px responsive width, `document.documentElement.scrollWidth` equaled `window.innerWidth` (470), so the menu page had no horizontal document overflow | Ahmed Emad |
| T11 | Login with a wrong password | Clear error message | Pass (5 Dec 2026): fake invalid credentials displayed a clear invalid-email-or-password alert | Ahmed Emad |
| T12 | (real backend) a customer changes an order status through the API | Rejected with 403 | Pass (5 Dec 2026): FastAPI TestClient test `test_customer_cannot_advance_order_status` returned 403 with an in-memory test database; live-server check remains open | Ahmed Emad |
| T13 | (real backend) open the menu in the real-API frontend | Menu loads from FastAPI | Pass (5 Dec 2026): Chrome at `127.0.0.1:5174/menu` showed 82 dishes; Network panel showed FastAPI `/menu` and `/categories` returning 200 | Ahmed Emad |
