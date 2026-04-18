from collections.abc import Iterator

from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, sessionmaker

from core.config import get_settings
from models.relational import RelationalBase
from models.timeseries import TimeseriesBase

settings = get_settings()

relational_engine = create_engine(settings.relational_database_url, pool_pre_ping=True)
timeseries_engine = create_engine(settings.timeseries_database_url, pool_pre_ping=True)

RelationalSessionLocal = sessionmaker(bind=relational_engine, autoflush=False, autocommit=False, class_=Session)
TimeseriesSessionLocal = sessionmaker(bind=timeseries_engine, autoflush=False, autocommit=False, class_=Session)


def init_db() -> None:
    """Create all required tables and ensure Timescale extension when available."""

    RelationalBase.metadata.create_all(bind=relational_engine)
    TimeseriesBase.metadata.create_all(bind=timeseries_engine)

    try:
        with timeseries_engine.begin() as connection:
            connection.execute(text("CREATE EXTENSION IF NOT EXISTS timescaledb"))
            connection.execute(
                text(
                    "SELECT create_hypertable('time_series_data', 'timestamp', if_not_exists => TRUE, chunk_time_interval => INTERVAL '7 days')"
                )
            )
    except SQLAlchemyError:
        # Allows local fallback if Timescale extension is unavailable in non-timescaledb environments.
        pass


def get_relational_session() -> Iterator[Session]:
    """Yield relational database session."""

    db = RelationalSessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_timeseries_session() -> Iterator[Session]:
    """Yield time-series database session."""

    db = TimeseriesSessionLocal()
    try:
        yield db
    finally:
        db.close()
