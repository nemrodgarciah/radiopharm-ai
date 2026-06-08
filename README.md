# Radiopharm AI

> **From target to theranostic — AI-powered radiopharmaceutical discovery.**

Radiopharm AI accelerates radiopharmaceutical drug discovery by bridging clinical nuclear medicine knowledge with computational chemistry. Input a cancer target and get a curated literature summary, known theranostic agents, chelator candidates, synthetic routes, and a downloadable blueprint report.

## Quick Start

```bash
# Prerequisites: PostgreSQL 16+ running locally, Ollama (optional for AI)

# Backend
cd backend
pip install -e .
uvicorn app.main:app --reload

# Frontend
cd frontend
npm install
npm run dev
```

Or with Docker Compose:

```bash
docker compose -f infra/docker-compose.yml up
```

## Architecture

```
frontend/    Next.js 14 (App Router) + Tailwind CSS + shadcn/ui
backend/     FastAPI + Celery + PostgreSQL + pgvector
infra/       Docker Compose, Nginx config
```

## Status

**Phase 0 — Foundation** ✅ Scaffolding, database models, Auth, Docker Compose, CI/CD.

## License

MIT
