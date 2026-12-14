# Software Architecture

## Style

The site uses a client-server architecture. The React single-page application sends JSON requests through one API adapter. During local UI development the adapter talks to json-server; when VITE_API_MODE=real, it uses the FastAPI REST API. This keeps page components independent of the selected API implementation.

## Components

```mermaid
flowchart LR
  Browser[React website in browser] --> Adapter[services/api.js]
  Adapter -->|mock mode| Mock[json-server on port 3001]
  Adapter -->|real mode| API[FastAPI REST API on port 8000]
  Mock --> MockData[server/mock/db.json]
  API --> Auth[JWT authentication and role checks]
  API --> Routers[Auth, menu, orders, reservations, settings]
  Routers --> ORM[SQLAlchemy models and sessions]
  ORM --> DB[(SQLite database)]
  Seed[seed.py] -->|imports starter data once| MockData
  Seed -->|writes hashed users and project data| DB
```

services/api.js adapts the mock and real endpoint shapes for the pages. In the real backend, FastAPI routers validate request data and apply authentication, role, ownership, pricing, and status rules. SQLAlchemy maps the validated operations to SQLite, including restaurant settings. The separate seed.py command imports starter data into SQLite and hashes the demo account passwords. Runtime API requests do not read the mock JSON file.

## Technology stack
| Layer | Technology | Why |
|---|---|---|
| Frontend | React 19, Vite, React Router 7, Bootstrap 5.3, JavaScript | React components and routing support the browser app; Vite provides local development and production builds; Bootstrap and the Velora styles provide responsive layout. |
| API adapter | client/src/services/api.js | Keeps network calls in one place and selects mock or real API behavior through environment settings. |
| API (development) | json-server 0.17.4 | Serves the mock JSON collections for frontend work without requiring the real backend. |
| Backend | Python, FastAPI, Pydantic, SQLAlchemy | FastAPI exposes JSON REST routes, Pydantic validates payloads, and SQLAlchemy maps application data to database tables. |
| Database | SQLite | Provides the local relational database used by the real backend without a separate database service. |
| Authentication | JWT and bcrypt | JWT protects authenticated requests; bcrypt stores password hashes instead of plaintext passwords in the real backend. |

## Data flow and configuration

- Mock mode uses VITE_API_URL=http://localhost:3001 and json-server's camelCase collections.
- Real mode uses VITE_API_MODE=real and VITE_API_URL=http://localhost:8000; protected requests include a bearer token.
- The API adapter maps differences such as the mock's separate orderItems collection and the real API's nested order items response.
- The backend creates tables from SQLAlchemy metadata at application startup. Run python seed.py separately to import the mock data; seeding is idempotent for the records in the source file.
- Local API secrets and production CORS origins are configured outside source control. Hosting and the production database have not yet been selected.
