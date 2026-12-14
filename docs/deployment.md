<!--
FILE      : docs/deployment.md
DEPI ITEM : Implementation / Additional deliverables - Deployment Strategy
OWNER     : Ahmed Emad (suggested - change if the team reassigns)
DUE       : 30 Nov 2026
WHAT TO DO:
  1. Write the exact steps used to deploy the frontend (Netlify or Vercel) and the backend, with the final links.
  2. Note the environment variable VITE_API_URL for production.
  3. The SPA redirect files already exist: client/public/_redirects (Netlify) and client/vercel.json (Vercel).
Delete this comment block when the file is done.
-->

# Deployment

**Status:** Not deployed. The team has not recorded hosting providers or live URLs. Fill in the provider-specific commands and URLs after selecting the hosts; do not treat local tests as deployment evidence.

## Hosting and live links

| Service | Provider | URL | Status |
|---|---|---|---|
| Frontend | Pending team decision | Pending | Not deployed |
| FastAPI backend | Pending team decision | Pending | Not deployed |

## Release sequence

1. Choose a frontend host and a Python-capable API host. Confirm each host supports the project's runtime and persistent storage requirements.
2. Deploy the FastAPI application from `server/`. Configure a private `SECRET_KEY` of at least 32 characters, a production `DATABASE_URL` backed by persistent storage, and `CORS_ORIGINS` containing the exact frontend origin. Order pickup and reservation date validation use `Africa/Cairo`, independent of the host's local timezone. Keep all secret values in the host's secret settings.
3. Run `seed.py` only when importing the starter menu and demo records. FastAPI initializes the restaurant settings row on startup; normal API requests read settings from the database and do not need `server/mock/db.json`.
4. Deploy the client from `client/` using `npm run build`. Apply the SPA rewrite configuration already provided for the chosen host so direct page links resolve to `index.html`.
5. Set the client build environment to `VITE_API_MODE=real` and `VITE_API_URL` to the deployed API origin, then build and deploy again. Vite embeds these values at build time.
6. Verify the API health endpoint and `/docs`, then run the customer, admin, order, and reservation flows against the deployed services. Confirm data survives an API restart and document how to back it up and restore it.
7. Record the provider-specific build/start commands, environment-variable names, live URLs, verification date, and test results in this file and the root README.

## Environment variables

| Name | Where | Purpose | Production value |
|---|---|---|---|
| `VITE_API_MODE` | Frontend build | Selects the FastAPI adapter | `real` |
| `VITE_API_URL` | Frontend build | FastAPI origin | Pending deployment |
| `SECRET_KEY` | Backend secret settings | Signs JWTs; use a private random value of at least 32 characters | Set in the host; never commit it |
| `DATABASE_URL` | Backend runtime | Points to the persistent SQLite database | Pending host/storage choice |
| `CORS_ORIGINS` | Backend runtime | Allows the deployed frontend to call the API | Exact frontend origin, pending deployment |

## Release checks

- [ ] Select hosts and record live URLs above.
- [ ] Configure the backend secret, CORS origin, persistent database, backup/restore procedure, and confirmed restaurant timezone.
- [ ] Build the frontend with the production API mode and URL.
- [ ] Verify direct navigation, authentication, menu, checkout, order tracking, admin actions, and reservations on the live site.
- [ ] Record production test results and update the root README with the live link.
