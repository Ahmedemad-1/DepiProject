# Restaurant Website – DEPI Graduation Project

A restaurant website with online pickup ordering and table reservation, plus an admin dashboard.
Restaurant name: **VELORA** (one-line change in `client/src/config/brand.js`). Look: the Velora design by [FRIEND'S NAME] (dark, warm, cream and serif), see `docs/design/ui-guidelines.md`. Merge details: `docs/MERGE_REPORT.md`.

## Features
- Browse the menu by category, search, and filter (price, vegetarian)
- Dish details with size (small / medium / large) and optional extras
- Cart saved in the browser, checkout for **pickup only**, demo payment (no real money)
- Order tracking: received → preparing → ready → picked up
- Table reservation
- Admin: manage menu items, orders, and reservations

## Team
| Member | Responsibility (proposed – edit as agreed) |
|---|---|
| Ahmed Emad | Backend and database, GitHub and deployment, README and API docs |
| Ahmed Taher | Home, Menu, Dish details |
| Shorouk | Cart, Checkout, Order tracking |
| Heba Talaat | Login/Register, Reservation, Admin dashboard (UI) |

## Tech stack
- Frontend: React (Vite), Bootstrap (dark theme) + the Velora design system, React Router, Lora + Sora fonts, lucide icons
- API for development: json-server (fake API from `server/mock/db.json`)
- Real backend + database: Python + FastAPI + SQLite in `server/`
- Design: Figma
- Deployment: Netlify / Vercel (frontend)

## Repository structure
```
client/      React website
server/      backend, database schema, and mock data
docs/        planning, design, testing, API docs, user manual
.github/     pull request template
```

## Run it locally
Requirements: Node.js 20+ and Git.

```bash
git clone <repo-url>
cd restaurant-project/client
npm install
cp .env.example .env        # Windows: copy .env.example .env
npm run mock                # terminal 1 – API on http://localhost:3001
npm run dev                 # terminal 2 – site on http://localhost:5173
```

### Run the real backend

The mock API remains the default for frontend work. To start the real API, follow the
Windows PowerShell or macOS/Linux steps in [`server/README.md`](server/README.md), then set
`VITE_API_MODE=real` and `VITE_API_URL=http://localhost:8000` in `client/.env` and restart
the Vite dev server. The backend's interactive API docs are at `http://localhost:8000/docs`.

### Demo accounts (mock data only – never use real passwords)
| Role | Email | Password |
|---|---|---|
| Admin | admin@restaurant.test | Admin@123 |
| Customer | customer1@example.test | Test@123 |

## Documentation
- Project plan: `docs/planning/`
- Design (wireframes, ERD, diagrams): `docs/design/`
- Testing: `docs/testing/`
- Every deliverable, owner, and due date: `docs/DELIVERABLES.md`
- Pages, files, and owners: `docs/pages.md`
- API contract: `docs/api.md`
- Backend setup: `server/README.md`
- User manual: `docs/user-manual.md`
- How we work on GitHub: `CONTRIBUTING.md`
- AI assistant instructions (for Claude): `CLAUDE.md`

## Live demo
Link: _to be added after deployment_
