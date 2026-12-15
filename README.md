# VELORA — DEPI Graduation Project

**Track:** React Front-End Development | **Project type:** Responsive restaurant ordering and table reservation web application | **Repository:** [Ahmedemad-1/DepiProject](https://github.com/Ahmedemad-1/DepiProject)

VELORA brings a restaurant menu, pickup ordering, order tracking, table reservations, and staff administration together in one web application. The React client can use either a local json-server mock API or the project's FastAPI backend with a SQLite database.

> **Project status:** The frontend is deployed at [restaurant-velora.vercel.app](https://restaurant-velora.vercel.app/). The checkout is a demonstration flow; do not enter real payment-card details.

## Live deployment

[Open the VELORA website](https://restaurant-velora.vercel.app/)

## Project overview

Customers can browse dishes, customize an item, keep a cart across page refreshes, submit a pickup order, follow its status, and request a table reservation. Staff with the admin role can manage menu items, orders, and reservations. The React client communicates with a centralized API adapter that supports both the mock API and the real FastAPI service.

### Main features

- Menu browsing by category, search, price, and vegetarian filters
- Dish details with available sizes, optional extras, quantities, and calculated prices
- Persistent shopping cart and pickup-only checkout
- Demo cash/card payment selection; no real card data is processed or stored
- Customer registration, sign-in, order history, and order status tracking
- Table reservation requests with date, time, and party-size validation
- Admin dashboard for menu, order, and reservation management
- Responsive VELORA design system with local fonts, brand assets, and dish photography

## Technology

| Area | Technologies |
|---|---|
| Frontend | React 19, JavaScript, Vite 8, React Router 7, Bootstrap 5.3, lucide-react |
| Backend | Python, FastAPI, Pydantic, SQLAlchemy |
| Database | SQLite (7 relational tables) |
| Local mock API | json-server with `server/mock/db.json` |
| Authentication | JWT and bcrypt password hashing in the real backend |
| Quality and tooling | pytest, oxlint, Prettier |
| Design | VELORA design system, project wireframes, Lora and Sora fonts |

Declared client dependencies and versions are maintained in [`client/package.json`](client/package.json); backend dependencies are pinned in [`server/requirements.txt`](server/requirements.txt).

## Run locally

### Requirements

- Node.js 20 or newer and npm
- Python 3.10 or newer for the FastAPI backend
- Git

### Quick start on Windows

Run the one-click launcher from the repository root:

```bat
run_velora.bat
```

It installs the client and backend dependencies, creates local environment files if needed, starts FastAPI and Vite against the configured database, then opens the site. FastAPI creates missing tables and default restaurant settings at startup. The launcher does not import or overwrite records from `server/mock/db.json`. The site is at `http://localhost:5173/`; FastAPI is at `http://localhost:8000/` and its interactive API reference is at `http://localhost:8000/docs`.

### Start the mock API and client manually

```powershell
cd client
npm install
Copy-Item .env.example .env
npm run mock
```

In a second terminal:

```powershell
cd client
npm run dev
```

Open `http://localhost:5173/`. The client environment defaults to `VITE_API_MODE=mock` and `VITE_API_URL=http://localhost:3001`. The mock API serves `server/mock/db.json`.

### Start the real FastAPI backend

In a terminal, prepare and run the backend:

```powershell
cd server
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload
```

In `client/.env`, select the real API and restart Vite:

```dotenv
VITE_API_MODE=real
VITE_API_URL=http://localhost:8000
```

For macOS/Linux commands and backend details, see [`server/README.md`](server/README.md). Keep `.env` files and the generated SQLite database out of Git. The backend requires a private `SECRET_KEY` of at least 32 characters; `run_velora.bat` generates one for a local setup.

### Demo accounts

These credentials are for the seeded demonstration environment only. Change them before any shared or deployed use, and never reuse personal passwords.

| Role | Email | Password |
|---|---|---|
| Admin | `admin@restaurant.test` | `Admin@123` |
| Customer | `customer1@example.test` | `Test@123` |

### Useful client commands

Run from `client/`:

```bash
npm run build       # create the production client build
npm run lint        # lint the client source
npm run check:images # check local menu image references
```

## API integration

All client API calls are centralized in [`client/src/services/api.js`](client/src/services/api.js). Set `VITE_API_MODE=mock` to use json-server or `VITE_API_MODE=real` to use FastAPI. The adapter handles differences between the two APIs, including authentication and order-item response shapes.

The real backend exposes registration and login, categories, settings, menu reads and admin edits, customer orders and order status actions, and reservations. Protected requests use `Authorization: Bearer <token>`. Customer routes are limited to the signed-in customer's data; admin operations require the admin role. The API calculates order prices from database menu data rather than trusting client totals. Endpoint details, payloads, permissions, and validation behavior are documented in [`docs/api.md`](docs/api.md).

The contact form uses Web3Forms when configured with `VITE_WEB3FORMS_KEY`. Do not commit API keys or secrets.

## Architecture

```text
Browser
  └── React 19 + React Router
        ├── AuthContext / CartContext
        └── services/api.js
              ├── json-server (local mock mode)
              └── FastAPI → SQLAlchemy → SQLite (real API mode)
```

The database contains users, categories, menu items, menu extras, orders, order items, reservations, and restaurant settings. FastAPI reads and writes live application data in the configured database. `server/mock/db.json` is only an optional starter-data source for `seed.py`; it is not needed by the running API.

## Project documentation

The repository includes the planning, analysis, design, and presentation materials for the project:

- **Project planning:** [Planning index](docs/planning/README.md), [full project plan](docs/planning/PROJECT_PLAN.docx), [proposal](docs/planning/proposal.md), [team roles](docs/planning/roles.md), [risk assessment](docs/planning/risk-assessment.md), and [KPIs](docs/planning/kpis.md).
- **Stakeholder analysis:** [Stakeholders](docs/requirements/stakeholders.md).
- **Database design:** [ERD](docs/design/erd.md), [database schema](docs/design/database-schema.md), and [SQLite DDL](server/schema.sql).
- **UI/UX design:** [UI guidelines](docs/design/ui-guidelines.md) and [wireframes and screenshots](docs/design/wireframes/README.md).
- **Presentation:** [Editable PowerPoint](docs/presentation/presentation.pptx), [PDF copy](docs/presentation/presentation.pdf), and [defense guide](docs/presentation/defense-guide.md).
- [Project documentation PDF](docs/presentation/project-documentation.pdf)
- [Functional and non-functional requirements](docs/requirements/functional-requirements.md) and [user stories](docs/requirements/user-stories.md)
- [API contract](docs/api.md)
- [DEPI Infogram PNG](docs/presentation/infographic.png) and [editable PPTX](docs/presentation/infographic.pptx)
- [Deployment readiness notes](docs/deployment.md)
- [Deliverables checklist](docs/DELIVERABLES.md)

The project has design documents and wireframes; a Figma URL has not been provided. The frontend is publicly available at [restaurant-velora.vercel.app](https://restaurant-velora.vercel.app/).

## User manual

Customer accounts are required to order, reserve a table, and view order history. Admin pages require an account with the admin role. Ask the project team for demo account details. Payment is for demonstration only; never enter real card details.

### For customers

#### Browse the menu and choose a dish

1. Open **Menu** from the navigation bar.
2. Search by dish name or use the category, price, and vegetarian filters.
3. Open a dish to see its description, available sizes, extras, and price.
4. Choose a size and any extras, set the quantity, then select **Add to Cart**.
5. Open the cart to review items. Use the plus/minus controls to change quantity, **Remove** to delete an item, or **Clear Cart** to empty it. Different sizes or extra combinations appear as separate lines.

#### Place a pickup order

1. Open the cart and select **Proceed to Checkout**.
2. Sign in or create a customer account if prompted. The cart is saved in this browser.
3. Choose an available pickup time and one of the payment options shown on the checkout form.
4. Review the order summary and submit the order.
5. After confirmation, open the order to follow its status: **received**, **preparing**, **ready**, then **picked up**.

Use only the demo payment inputs supplied by the application. A customer can cancel an order while its status is **received**.

#### Track an order

1. Select **My Orders** in the navigation bar.
2. Open an order to see its items, pickup details, and status progress.
3. The tracking page refreshes the order status periodically while open.
4. If the order is still **received**, use the cancellation action if needed.

Only the order owner and an admin can view an order.

#### Reserve a table

1. Select **Book a Table**.
2. Sign in or create a customer account if prompted.
3. Choose a date and time within the displayed opening hours, enter a party size, and provide a valid Egyptian mobile number. Add a note if needed.
4. Submit the request. A new reservation starts as **pending**; restaurant staff may confirm or cancel it.
5. Open **My Profile** to view reservations. A reservation can be cancelled while it is pending.

### For administrators

1. Sign in with an account that has the admin role. Customer accounts cannot open admin pages.
2. Open **Admin** to view the dashboard.
3. Open **Manage Menu** to add or edit dishes, change availability, or remove a dish.
4. Open **Manage Orders** to review orders and advance their status. An order can be cancelled while it is **received**.
5. Open **Manage Reservations** to review requests and confirm or cancel pending reservations.

Instructions describe the current application flows. Production behavior and screenshots from a deployed site have not been verified because the project is not deployed.

## Technical documentation

### System architecture

The client is a React 19 single-page application built with Vite. React Router maps pages, while React Context holds authentication and cart state. API calls are centralized in `client/src/services/api.js`; the adapter selects json-server or FastAPI through `VITE_API_MODE` and translates differences between their request and response formats. The mock API stores order items in a separate collection; FastAPI returns them nested in each order.

The real API uses FastAPI, SQLAlchemy for relational persistence, and Pydantic for request and response validation. Request dependencies provide a database session and authenticated user. `server/app/main.py` creates missing tables from SQLAlchemy metadata at application startup. This is table creation, not a migration system: changes to existing tables require an explicit schema migration. `server/schema.sql` is the standalone SQLite schema reference and should stay aligned with the models.

### Database and seed data

The database stores users, categories, menu items, menu extras, orders, order items, and reservations. API properties use camelCase; SQLite columns use snake_case. See the [ERD](docs/design/erd.md) and [database schema notes](docs/design/database-schema.md) for relationships and fields.

The default database is `server/restaurant.db`, configurable with `DATABASE_URL`. SQLite connections enable foreign keys. On startup, FastAPI creates missing tables and inserts default settings if needed. API requests do not read `server/mock/db.json`. An admin can update settings with `PUT /settings`. `server/seed.py` is optional: run it only if you intentionally want to import the bundled menu, demo users, orders, and reservations from the JSON file. It can overwrite matching records, so the launcher never runs it.

### Authentication and access control

Registration creates customer accounts only. Passwords are stored as bcrypt hashes. Login and registration return a short-lived JWT signed with `SECRET_KEY`; protected routes decode the token and load the current user from the database. Admin routes check the user's database role on each request. Missing or invalid authentication returns HTTP 401; a customer attempting an admin-only action receives HTTP 403.

The API refuses to start without a private signing key of at least 32 characters and rejects the sample placeholder. Keep the real key in an uncommitted local environment file or the deployment host's secret settings. Configure `CORS_ORIGINS` with the deployed frontend origin; the default allows the local Vite origin.

### Orders and reservations

The API accepts pickup orders only. It rejects pickup times in the past or outside `settings.openingHours`. Naive pickup timestamps and reservation date checks use `Africa/Cairo`, independent of the backend host timezone. For each order line, the backend reloads the dish and extras, checks availability, supported size, and selected extras, then calculates the unit price from the base price, configured size multiplier, and extras. It ignores client-supplied user IDs, prices, and totals. Each order line stores a copy of the dish name and unit price so later menu edits do not rewrite order history.

`card_demo` is only a payment-method label; the API does not accept or store card numbers, expiry dates, or security codes. Customers can read their own orders and reservations. Admins can read all records and change allowed statuses. Orders follow `received → preparing → ready → picked_up`; cancellation is allowed only while received. Reservations must use an allowed date and opening time, have a party size from 1 to 10, and cannot duplicate a customer's pending reservation for the same date and time.

### API reference and release notes

See [`docs/api.md`](docs/api.md) for endpoint paths, fields, permissions, and error responses. FastAPI provides interactive documentation at `/docs` while the backend is running. Restaurant settings are stored in the configured database and can be changed by an admin through `PUT /settings`.

The frontend is deployed. Complete production checks for the API, CORS, database persistence, and backups before using it with real customer data. Record provider details and verification results in [`docs/deployment.md`](docs/deployment.md).

## Repository layout

```text
client/                 React application, pages, components, assets
server/                 FastAPI application, SQLite schema, seed data, mock API
docs/requirements/      Functional/non-functional requirements, stakeholders, use cases
docs/design/            Architecture, diagrams, design guidelines, wireframes
docs/planning/          Proposal, plan, roles, risks, and project planning
docs/presentation/      Presentation, Infogram, and defense guide
docs/                   Manuals, technical docs, API docs, PDFs, deployment notes
run_velora.bat          Windows local launcher
```

## Project team

The current responsibility map is documented in [`docs/planning/roles.md`](docs/planning/roles.md). Confirm role assignments with the team before final submission. Contribution evidence and repository history are available through the [project GitHub repository](https://github.com/Ahmedemad-1/DepiProject).

## License and deployment

No license file is currently recorded in this repository. The public frontend URL is [restaurant-velora.vercel.app](https://restaurant-velora.vercel.app/).
