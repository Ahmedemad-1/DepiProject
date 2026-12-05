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

## Execution record (5 Dec 2026)

- The frontend mock API and Vite dev server started successfully.
- No browser acceptance cases were completed: the computer-use helper stopped because it could not verify the active browser URL.
- `python -m pytest -q` from `server/` stopped during collection: `ModuleNotFoundError: No module named 'fastapi'`. The 13 automated backend tests therefore have no pass/fail result yet.
- T3 and T4 are blocked by the Cart placeholder; T7 is blocked by the Reservation placeholder listed in `docs/pages.md`.
- Supporting checks (not acceptance tests): `npm run build` passed; `npm run lint` exited successfully with 14 warnings; `npm run format:check` failed on 7 files; `server/schema.sql` executed in SQLite memory with no foreign-key violations.

The table distinguishes unrun tests from failures. Re-run and fill in the Tester column when
the dependencies and browser checks are available. Record only verified application bugs in
`bug-report.md`.

| # | Scenario | Expected result | Result | Tester |
|---|---|---|---|---|
| T1 | Search for a dish by name | Only matching dishes appear | Not run: browser check unavailable | |
| T2 | Filter by category and vegetarian | Only matching dishes appear | Not run: browser check unavailable | |
| T3 | Add a dish with size and extras | Shows in the cart with the correct price | Blocked: Cart page is a placeholder | |
| T4 | Refresh the page with a full cart | Cart stays the same | Blocked: Cart page is a placeholder | |
| T5 | Open /checkout while logged out | Redirected to the login page | Not run: browser check unavailable | |
| T6 | Pay with a card number ending in 0000 | Rejection message, no order created | Blocked: browser check unavailable; cart flow is incomplete | |
| T7 | Reserve with a past date or 12 people | Error message, reservation not sent | Blocked: Reservation page is a placeholder | |
| T8 | Admin changes an order status | Customer sees the new status | Not run: browser/API check unavailable | |
| T9 | A normal user opens /admin | Blocked and redirected | Not run: browser check unavailable | |
| T10 | Open the site on a phone | Layout fine, no horizontal scrolling | Not run: phone viewport check unavailable | |
| T11 | Login with a wrong password | Clear error message | Not run: browser check unavailable; backend test suite could not collect | |
| T12 | (real backend) a customer changes an order status through the API | Rejected with 403 | Not run: backend dependencies missing; no matching automated test currently exists | |
