# Deployment Diagram

```mermaid
flowchart LR
  Browser[User Browser] -->|HTTPS / Static SPA| Frontend[Frontend Host: Vercel / Netlify]
  Frontend -->|REST + Bearer JWT| Backend[FastAPI Backend Service]
  Backend -->|SQLAlchemy ORM| DB[(Relational Database: SQLite / PostgreSQL)]

  subgraph Local Development & Live Demo
    Vite[Vite Dev Server :5173] -->|VITE_API_MODE=real| Uvicorn[FastAPI Uvicorn :8000]
    Vite -->|VITE_API_MODE=mock| JsonSrv[json-server :3001]
    Uvicorn --> LocalDB[(server/restaurant.db)]
  end
```

See [`docs/deployment.md`](../deployment.md) for the production readiness checklist and environment variables (`SECRET_KEY`, `CORS_ORIGINS`, `DATABASE_URL`, `VITE_API_MODE`, `VITE_API_URL`).
