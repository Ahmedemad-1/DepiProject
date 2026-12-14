# Restaurant Website – DEPI Graduation Project

A restaurant website with online pickup ordering and table reservation, plus an admin dashboard.
Restaurant name: **VELORA** (one-line change in `client/src/config/brand.js`). Design system: dark, warm editorial look with cream and serif typography (see `docs/design/ui-guidelines.md`). Merge details: `docs/MERGE_REPORT.md`.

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
| Ahmed Taher | Home, Menu, Dish details, Contact |
| Shorouk | Cart, Checkout, Order tracking |
| Heba Talaat | Login/Register, Reservation, Admin dashboard (UI) |

## Tech stack
- Frontend: React 19, Vite 8, JavaScript, React Router 7, Bootstrap 5.3, lucide-react, Lora and Sora fonts
- API for development: json-server 0.17.4 using `server/mock/db.json`
- Real backend + database: Python, FastAPI, SQLAlchemy, Pydantic, and SQLite in `server/`
- Design: Velora design system and project wireframes; the Figma URL has not been supplied
- Deployment target: Netlify or Vercel; the project has not been deployed yet

### Client dependencies

Runtime dependencies (`client/package.json`):

- `react` and `react-dom` 19.3.1
- `react-router-dom` 7.18.5
- `bootstrap` 5.3.8
- `lucide-react` 1.68.0

Development dependencies:

- `vite` 8.3.5 and `@vitejs/plugin-react` 6.2.1
- `json-server` 0.17.4 (mock API)
- `oxlint` 1.89.0 (lint)
- `prettier` 3.6.2 (formatting)
- `@fullhuman/postcss-purgecss` 9.1.0 (production CSS cleanup)

An optional Windows Rolldown binding is listed in `optionalDependencies` for Windows builds.
The versions above are the package manifest's declared versions; the `^` prefix allows
compatible updates when dependencies are installed.

## API integration

All frontend API requests go through `client/src/services/api.js`. The adapter uses
`VITE_API_MODE=mock` with json-server by default, or `VITE_API_MODE=real` to use FastAPI.
Set `VITE_API_URL` in the local `client/.env` file and restart Vite after changing it.
The mock API runs on port 3001 and FastAPI runs on port 8000. See [`docs/api.md`](docs/api.md)
for endpoints, request behavior, authentication, and the differences between the two APIs.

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
- Project overview PDF: `docs/project-documentation.pdf`
- Final presentation & defense guide: `docs/presentation/presentation.pptx`, `docs/presentation/presentation.pdf`, `docs/presentation/infographic.png`, `docs/presentation/defense-guide.md`
- Project plan: `docs/planning/`
- Design (wireframes, ERD, diagrams): `docs/design/`
- Testing: `docs/testing/`
- Every deliverable, owner, and due date: `docs/DELIVERABLES.md`
- Pages, files, and owners: `docs/pages.md`
- API contract: `docs/api.md`
- Backend setup: `server/README.md`
- User manual: `docs/user-manual.md`

## Live demo
- Local one-click launch (Windows): run `run_velora.bat` to start FastAPI (`http://localhost:8000`) and Vite (`http://localhost:5173`).
- Public URL: Not deployed yet. Add the public URL here after deployment is complete.
