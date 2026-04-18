# Open Global Intelligence Platform (OGIP)

OGIP is an open-source, modular global intelligence platform for finance, macroeconomics, geopolitics, and trend analysis.

## Monorepo structure

```text
/ogip
  /backend
    /api
    /services
    /models
    /schemas
    /core
  /frontend
  /data_pipeline
    /sources
    /jobs
  /infra
    docker-compose.yml
  /docs
```

## Core capabilities

- Multi-source ingestion (stocks, crypto, macro, events)
- Dual database model (PostgreSQL relational + TimescaleDB time-series)
- FastAPI API layer (`/assets`, `/timeseries`, `/macro`, `/events`, `/correlation`)
- Pearson + rolling correlation engine
- Next.js dashboard with polling-based real-time updates
- Docker Compose local runtime

## Quick start

1. Copy env template:

```bash
cp /home/runner/work/ogip/ogip/.env.example /home/runner/work/ogip/ogip/.env
```

2. Start all services:

```bash
docker compose -f /home/runner/work/ogip/ogip/infra/docker-compose.yml up --build
```

3. Open:

- Frontend: `http://localhost:3000`
- Backend: `http://localhost:8000`
- FastAPI docs: `http://localhost:8000/docs`

## Running ingestion job manually

```bash
cd /home/runner/work/ogip/ogip
PYTHONPATH=/home/runner/work/ogip/ogip python -m data_pipeline.jobs.ingest_job
```

## Environment variables

- `RELATIONAL_DATABASE_URL`
- `TIMESERIES_DATABASE_URL`
- `REDIS_URL`
- `API_V1_PREFIX`
- `LOG_LEVEL`
- `NEXT_PUBLIC_API_BASE_URL`

## API usage

See `/home/runner/work/ogip/ogip/docs/api_examples.md`.

## Architecture diagram

See `/home/runner/work/ogip/ogip/docs/architecture.md`.

## Planned extensions

- AI insights module
- Premium datasets module
- Alerting/notifications
- User accounts and workspace controls
