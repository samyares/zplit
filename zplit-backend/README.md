# Zplit — Backend

Backend API for **Zplit**, an expense-splitting app.

## Tech stack

- **Python 3.12** + **FastAPI**
- **PostgreSQL** (in Docker)
- **SQLAlchemy (async)** + **Alembic** for migrations
- **uv** for package management
- Runs fully in **Docker** via docker-compose

## Quick start

```bash
cp .env.example .env        # defaults are fine for local dev
docker compose up --build
```

Then check the API is alive:

```bash
curl http://localhost:8000/health   # -> {"status": "ok"}
```

Interactive API docs: http://localhost:8000/docs
