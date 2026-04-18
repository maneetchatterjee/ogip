from __future__ import annotations

from datetime import UTC, datetime
import os
from pathlib import Path
import sys

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.append(str(ROOT))

from backend.models.relational import Event, MacroIndicator
from backend.models.timeseries import TimeSeriesData
from data_pipeline.sources.crypto import CryptoSource
from data_pipeline.sources.events import EventSource
from data_pipeline.sources.macro import MacroSource
from data_pipeline.sources.stocks import StockSource


def run_ingestion(relational_database_url: str, timeseries_database_url: str) -> None:
    """Run one ingestion cycle across all configured connectors."""

    relational_engine = create_engine(relational_database_url, pool_pre_ping=True)
    timeseries_engine = create_engine(timeseries_database_url, pool_pre_ping=True)

    relational_session_factory = sessionmaker(bind=relational_engine, autoflush=False, autocommit=False, class_=Session)
    timeseries_session_factory = sessionmaker(bind=timeseries_engine, autoflush=False, autocommit=False, class_=Session)

    now = datetime.now(UTC)

    with timeseries_session_factory() as ts_db:
        for source in (StockSource(), CryptoSource()):
            records = source.fetch(now)
            ts_db.add_all(TimeSeriesData(**record) for record in records)
        ts_db.commit()

    with relational_session_factory() as relational_db:
        macro_records = MacroSource().fetch(now)
        event_records = EventSource().fetch(now)
        relational_db.add_all(MacroIndicator(**record) for record in macro_records)
        relational_db.add_all(Event(**record) for record in event_records)
        relational_db.commit()


if __name__ == "__main__":
    run_ingestion(
        relational_database_url=os.getenv("RELATIONAL_DATABASE_URL", "postgresql+psycopg://ogip:ogip@localhost:5432/ogip"),
        timeseries_database_url=os.getenv("TIMESERIES_DATABASE_URL", "postgresql+psycopg://ogip:ogip@localhost:5433/ogip_timeseries"),
    )
