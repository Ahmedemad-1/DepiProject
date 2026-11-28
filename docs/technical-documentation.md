# Technical Documentation

## Architecture
The frontend is a React 19 application built with Vite. React Router handles page navigation; Context stores authentication and cart state. All restaurant API calls go through `client/src/services/api.js`, which supports the json-server mock and the FastAPI backend. The real API is backed by SQLite through SQLAlchemy. CORS origins and database/auth settings come from environment variables.

## Database
The relational schema is defined in [`server/schema.sql`](../server/schema.sql), with matching SQLAlchemy models in `server/app/models.py`. The main entities are users, categories, menu items and extras, orders and order items, and reservations. Menu data uses camelCase in the JSON API and snake_case in SQLite. See the [ERD](design/erd.md) and [database schema notes](design/database-schema.md) for relationships and field details. Settings are currently loaded from `server/mock/db.json`.

## API
The endpoint paths, access rules, fields, and errors are listed in [`docs/api.md`](api.md). FastAPI also serves interactive documentation at `/docs`. Passwords are stored as bcrypt hashes. Login and registration return short-lived JWTs; protected endpoints load the user and role from the database. Order prices are recomputed from menu data on the server, and card details are not accepted or stored.

## How to run and deploy
See the [root README](../README.md) for frontend setup and the [server README](../server/README.md) for backend setup. Deployment links and host-specific settings will be added to [deployment.md](deployment.md) after the services are deployed.
