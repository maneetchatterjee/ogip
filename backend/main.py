from fastapi import FastAPI

from api.routes import assets, correlation, events, macro, timeseries
from core.config import get_settings
from core.database import RelationalSessionLocal, TimeseriesSessionLocal, init_db
from core.logging import configure_logging
from services.seed import seed_if_empty

settings = get_settings()
configure_logging(settings.log_level)

app = FastAPI(
    title=settings.project_name,
    version="0.1.0",
    description="Modular open-source data + finance intelligence platform",
)

app.include_router(assets.router, prefix=settings.api_v1_prefix)
app.include_router(timeseries.router, prefix=settings.api_v1_prefix)
app.include_router(macro.router, prefix=settings.api_v1_prefix)
app.include_router(events.router, prefix=settings.api_v1_prefix)
app.include_router(correlation.router, prefix=settings.api_v1_prefix)


@app.on_event("startup")
def startup() -> None:
    """Initialize database schema and seed sample data."""

    init_db()
    relational = RelationalSessionLocal()
    timeseries = TimeseriesSessionLocal()
    try:
        seed_if_empty(relational, timeseries)
    finally:
        relational.close()
        timeseries.close()


@app.get("/")
def root() -> dict[str, str]:
    """Health endpoint."""

    return {"status": "ok", "name": settings.project_name}
