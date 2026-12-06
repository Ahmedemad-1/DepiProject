# Technical Documentation

## System architecture

The client is a React 19 single-page app built with Vite. React Router maps the existing pages, while React Context holds authentication and cart state. Restaurant API calls are centralized in `client/src/services/api.js`. That adapter selects json-server or FastAPI using `VITE_API_MODE` and translates the differences between their request and response shapes. The mock stores order items in a separate collection; FastAPI returns them nested in each order.

The real API is a FastAPI app. SQLAlchemy maps the relational records, Pydantic validates API input/output, and request dependencies provide a database session and authenticated user. `server/app/main.py` creates missing tables from SQLAlchemy metadata during the application lifespan. This is table creation, not a migration system: changing an existing table still needs an explicit schema migration. `server/schema.sql` is the standalone SQLite schema reference and must stay aligned with the models.

## Database and seed data

The database contains users, categories, menu items, menu extras, orders, order items, and reservations. JSON API properties use camelCase; SQLite columns use snake_case. The [ERD](design/erd.md) and [database schema notes](design/database-schema.md) describe relationships and fields.

The default database is `server/restaurant.db`, configurable with `DATABASE_URL`. SQLite connections enable foreign keys. `server/seed.py` reads the mock records, upserts them, and hashes imported demo passwords. It does not clear unrelated rows. Public restaurant settings are currently read from `server/mock/db.json`, so the settings endpoint depends on that file being deployed with the backend.

## Authentication and access control

Registration creates customer accounts only. Passwords are stored as bcrypt hashes. Login and registration return a short-lived JWT signed with `SECRET_KEY`; protected routes decode the token and load the current user from the database. Admin routes check the database role on every request. Missing or invalid authentication returns 401; a customer attempting an admin-only action receives 403.

The API refuses to start without a private signing key of at least 32 characters and rejects the sample placeholder. Keep the real key in an uncommitted environment file locally or the deployment host's secret settings. Configure `CORS_ORIGINS` with the deployed frontend origin; the default is the local Vite origin.

## Orders and reservations

The API accepts pickup orders only. It rejects pickup times in the past or outside `settings.openingHours`; naive pickup timestamps and reservation date checks use `Africa/Cairo`, independent of the backend host timezone. For each order line, it reloads the dish and its extras, checks availability, supported size, and selected extras, then calculates the unit price from the base price, configured size multiplier, and extras. The server ignores client-supplied user IDs, prices, and totals. It stores a copy of each dish name and unit price so later menu edits do not rewrite order history. `card_demo` is only a payment-method label; the API does not accept or store card numbers, expiry dates, or security codes.

Customers can read their own orders and reservations. Admins can read all of them and change allowed statuses. Orders follow `received → preparing → ready → picked_up`; cancellation is allowed only while received. Reservations must be for a permitted date and opening time, have a party size from 1 to 10, and cannot duplicate a customer's pending reservation for the same date and time.

## API reference

The endpoint paths, fields, permissions, and error responses are listed in [`api.md`](api.md). FastAPI exposes interactive documentation at `/docs` when the backend is running. Settings are loaded from `server/mock/db.json`; keep the documented settings object in that file available in production.

## Local run and release

Use the [root README](../README.md) for frontend setup and [`server/README.md`](../server/README.md) for backend setup and the isolated test command. Set `VITE_API_MODE=real` and `VITE_API_URL` in the client environment to connect the frontend to FastAPI. Vite must be restarted after changing these values.

No service has been deployed yet. Before release, choose hosts, set the production signing key and CORS origin, provide persistent database storage, define a backup and restore process, and verify the frontend against the live API. Record the selected hosts and URLs in [`deployment.md`](deployment.md) after they are chosen; do not treat local test results as live integration evidence.
