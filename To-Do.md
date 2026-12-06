# DEPI Graduation Project: Restaurant Website To-Do List

**Updated against the repository on Dec 6, 2026.** Customer cart, order-list, reservation, and profile pages now have implementations. Frontend build passes; backend suite passes 45 tests with one Starlette/httpx deprecation warning. Browser checks T1–T5, T9–T11, and T13 passed; API case T12 passed in FastAPI TestClient. Browser checks T6–T8 remain outstanding.

Team: Ahmed Emad, Ahmed Taher, Shorouk, Heba Talaat

Stack in the repository: React 19 (Vite), Bootstrap, React Router, json-server 0.17.4, and a FastAPI + SQLite backend. Ahmed Emad has chosen to finish the FastAPI backend; its routers and data setup are implemented. The 45-test automated API suite passes in `server/.venv` with one Starlette/httpx deprecation warning.

Decisions in the repository: pickup only, small/medium/large sizes, optional extras, protected admin routes, English first with Arabic optional. The design is **Velora**; Nocturne is archived. Brand/contact details and opening hours still need team confirmation.

### Status key

- `[x]` Verified in the repository (or recorded as already done in the original checklist where the repo supports it).
- `[ ]` Still needed, incomplete, or not verifiable from the repository.
- **Optional / conditional** means it is not required for the core release unless the team or instructor says otherwise.

## Current snapshot

The current branch is `feature/finish-project`. Login/Register, Cart, Checkout, Orders, OrderTracking, Reservation, Profile, and the admin dashboard/management pages have implementations. `ProtectedRoute` enforces customer/admin access in development and production; json-server itself does not enforce roles. FastAPI routers, SQLAlchemy models, seed logic, and 45 API tests are present. All 45 API tests pass in `server/.venv` with one Starlette/httpx deprecation warning. The frontend production build passes and lint exits successfully with 14 warnings; formatting check fails on six files. Browser checks T1–T5, T9–T11, and T13 passed; API case T12 passed in TestClient. T6–T8, authenticated live write paths, deployment, and dish image coverage remain unverified; the local FastAPI menu/category read integration passed.

## Phase 0: Decisions

- [ ] Verify official DEPI deliverables, submission format, and grading criteria with the instructor; no evidence of this confirmation is in the repo.
- [ ] Confirm final brand details (name, logo, address, phone, email, schedule) with the team. Velora values exist, but `brand.js` says several are unconfirmed.
- [x] Use the Velora visual direction; Nocturne is archived and no longer current.
- [ ] Confirm the actual member assignments with the team. Repo ownership guidance is in `CLAUDE.md`; the original checklist's alternate split is stale.
- [x] Git workflow is documented in `CONTRIBUTING.md` (feature branches and pull requests); team practice still needs to be followed.
- [x] Ahmed Emad chose to finish the FastAPI backend; frontend mock mode remains available for development.

## Phase 1: Project setup

- [x] React/Vite app and project structure exist.
- [x] React Router routes are registered in `client/src/App.jsx`.
- [x] json-server script and mock database exist (`client/package.json`, `server/mock/db.json`).
- [x] Data schema and seed data exist; the menu is larger than the original 15–20 dish target.
- [x] Root and client README files contain setup instructions.

## Phase 2: Design system and layout

- [x] Velora theme, fonts, and styles are present.
- [x] Navbar, Footer, Layout, Loader, ErrorMessage, DishCard, and Logo exist.
- [x] Routes exist; all registered pages have implementations, but browser acceptance is outstanding.
- [x] FormInput is implemented and used by Login and Register.
- [ ] QuantitySelector remains a placeholder; dish quantity controls are implemented inline on the dish page.
- [x] StatusBadge and ConfirmModal are implemented for the admin pages.

## Phase 3: Paperwork and design

- [x] `orderItems`/`order_items` preserve the dish name at order time in the data contract and schema.
- [x] ERD and database-schema documents match the SQLAlchemy model/schema and preserve order item history; model/schema parity is covered in the backend suite.
- [ ] Wireframes are not present in `docs/design/wireframes/`; the README table is unticked. Confirm with the instructor whether all are required or whether screenshots of implemented pages are acceptable.
- [x] Problem statement, use-case descriptions, software architecture, ERD, and database schema documents are complete; the use-case draft should be reviewed by Heba Talaat.
- [ ] Wireframes and the order sequence diagram are still missing or incomplete; confirm with the instructor whether screenshots can replace the wireframes.
- [ ] Confirm whether overdue planning/design deliverables can still be submitted; repo cannot verify an instructor response.

## Phase 4: Menu and dish pages

- [x] Menu page: category selection, search, price filtering, vegetarian filtering, URL category parameter, loading/error/empty states are implemented inline in `client/src/pages/Menu.jsx`.
- [x] Dish details: sizes, extras, live unit price, add to cart, unavailable state, and not-found state are implemented in `client/src/pages/DishDetails.jsx`.
- [x] About and NotFound pages are implemented.
- **Optional:** Separate `CategoryTabs`, `SearchBar`, `FilterBar`, `SizeSelector`, `ExtrasSelector`, and `QuantitySelector` components are placeholders, but the corresponding browsing/customization behavior is inline in the pages. Extract them only if useful or required by the team.
- [ ] Verify dish photos against the menu data and add missing photos if needed. The image folder has site photos; dish image coverage was not checked record by record.
- [ ] Confirm the address, phone, email, and opening hours in `client/src/config/brand.js` with the team.

## Phase 5: Login and registration

- [x] Build Login and Register forms and connect them to the existing mock API and AuthContext.
- [x] Add field validation, login errors, return redirect, duplicate-email check, and customer-only registration.
- [x] Disable `BYPASS_AUTH` so protected routes are guarded in development too.
- [x] Verify logged-out checkout and signed-in customer admin-route guards in the browser (T5 and T9); login, registration, return redirect, and admin-account access still need verification.
- [x] Profile page lists the signed-in customer's reservations and supports cancellation while pending; verify in browser.

## Phase 6: Cart and checkout

- [x] `CartContext` supports add, quantity update, remove, clear, computed totals, and localStorage persistence; distinct size/extras make distinct cart lines.
- [x] FastAPI order creation rejects past pickup times and times outside the configured opening hours; automated coverage is in `server/tests/test_api.py`.
- [x] Cart page, `CartItem`, and `OrderSummary` are implemented; Checkout also has an implementation. Verify the full flow in browser.
- [ ] Verify checkout validation, pickup-time rules, cash/demo-card validation, decline behavior, and safe handling if saving an order fails partway.
- [ ] Verify success clears the cart and navigates to the new order with confirmation.

## Phase 7: Order history and tracking

- [x] Orders page uses a shared order card; OrderTracking has owner checks, 30-second refresh, and cancellation while status is `received`.
- [ ] Verify order history, ownership checks, tracking refresh, and cancellation in the browser.

## Phase 8: Table reservations

- [x] Reservation page validates date, opening hours, party size, phone format, and duplicate pending reservation; creates pending reservations and shows confirmation.
- [x] Reservation API rejects times earlier than the current local time when the reservation date is today; the form also prevents selecting a past time today.
- [x] Profile lists reservations and supports cancellation while pending.
- [ ] Verify reservation creation and cancellation in browser and real-backend mode.

## Phase 9: Admin pages

- [x] Dashboard, ManageMenu, ManageOrders, and ManageReservations have implementations using the existing admin routes and API helpers.
- [x] Add/edit dish form, availability toggle, order status actions, reservation status actions, search/filtering, and confirmation dialogs are implemented.
- [ ] Verify admin access and CRUD/status flows in the running app.

## Phase 10: Real backend (conditional on team decision)

The FastAPI/SQLite implementation is present. The API suite passes in the existing `server/.venv`; local read integration passed for FastAPI menu/categories, while authenticated live write flows and deployment remain open.

- [x] Ahmed Emad chose the FastAPI backend for completion.
- [x] Configuration, database models, seed, auth/security, and API routers are implemented against `docs/api.md` and `server/schema.sql`.
- [x] Pin the verified direct Python dependencies in `server/requirements.txt`; `pip check` reports no broken requirements in the existing backend environment.
- [x] Run the 45-test API suite; all tests pass with one Starlette/httpx deprecation warning in `server/.venv`.
- [x] Verify `server/schema.sql` table/column, foreign-key, check-constraint, and named-index parity against SQLAlchemy metadata in an in-memory SQLite test.
- [ ] Verify frontend flows against FastAPI by setting `VITE_API_MODE=real` and `VITE_API_URL`.
- **Optional:** Automated tests are optional per repository guidance.

## Phase 11: Arabic version (optional)

- **Optional / defer:** Arabic translation and RTL are explicitly optional. Prioritize the English core flows first.
- [ ] Only if the core release is complete and the team chooses to do it: add translations, language switch, RTL review, and Arabic font fallback.

## Phase 12: Testing and polish

- [ ] Investigate BUG-001: the 15-second frontend API timeout is implemented, but its error/retry state has not been verified in the affected runtime and the earlier port-5173 Loading cause remains undetermined. Complete T6–T8 with test customer/admin sessions; T1–T5, T9–T11 passed in browser checks. T10 measured no horizontal overflow at 470 CSS px. T12 passed in FastAPI TestClient with an in-memory database, and T13 passed against local FastAPI menu/category endpoints.
- [x] Run T12 and the automated API suite in the existing isolated environment; T12 passed and all 45 API tests passed with one Starlette/httpx deprecation warning.
- [ ] Record and resolve discovered bugs in `docs/testing/bug-report.md`.
- [ ] Verify remaining visitor, customer, and admin flows plus a ~375px viewport; T1–T5, T9, and T11 are recorded as browser passes.
- [x] Run lint, formatting check, and build: build passed; lint exited 0 with 14 warnings; formatting check failed on six files (`brand.js`, `About.jsx`, `Checkout.jsx`, `app.css`, `layout.css`, `pages.css`).
- [ ] Optional selector components still contain placeholders and import `PagePlaceholder.jsx`; the required menu and dish flows are implemented inline. Keep the helper until the team decides whether to finish or retire those optional components.

## Phase 13: Deployment

- [ ] Choose and deploy the API (json-server also needs a persistent host if used live).
- [ ] Deploy the frontend to Netlify or Vercel.
- [ ] Set production `VITE_API_URL` and verify the live flows.
- [x] Prepare the deployment runbook in `docs/deployment.md`; provider-specific commands and URLs remain pending host selection.
- [ ] Add the verified live link to the root `README.md` after deployment.

## Phase 14: Final documents and presentation

- [ ] Capture screenshots from the live site for the written instructions in `docs/user-manual.md` after deployment.
- [x] Document the implemented architecture, database startup/seed behavior, auth, order and reservation rules in `docs/technical-documentation.md`.
- [ ] Verify authenticated write flows in `docs/api.md` against the running frontend/backend; the local menu/category read integration passed, while live writes remain open. Add host and production settings to `docs/technical-documentation.md` after deployment.
- [ ] Update roles with contribution evidence and fill KPI results.
- [ ] Review each deliverable with the instructor and update `docs/DELIVERABLES.md` statuses.
- [ ] Complete presentation sections and rehearse each member's part.
- [ ] Complete infographic; ask instructor for the DEPI track name first. Backup demo video is optional unless required.

## Phase 15: Final submission

- [ ] Merge approved work through the team's PR workflow; do not commit directly to `main`.
- [ ] Clone/check out a fresh copy and verify the documented setup works.
- [ ] Submit required deliverables before the deadline.

## Definition of done

- [ ] Customer can register, browse/customize dishes, place pickup order, track it, and reserve a table.
- [ ] Admin can manage menu, orders, and reservations.
- [ ] English works across all shipped pages; Arabic is optional.
- [ ] Site is deployed and the live link works.
- [ ] README and required documentation are complete.
- [ ] Presentation/demo are prepared and rehearsed.
- [ ] Required deliverables have been submitted.

## Repository files to use as the source of truth

- Instructions and ownership: `CLAUDE.md`, `AGENTS.md`
- Pages and components: `docs/pages.md`, `client/src/`
- API contract: `docs/api.md`
- Schema and ERD: `server/schema.sql`, `docs/design/erd.md`
- Deliverables: `docs/DELIVERABLES.md`
