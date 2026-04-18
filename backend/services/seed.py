from datetime import UTC, datetime, timedelta

from sqlalchemy import select
from sqlalchemy.orm import Session

from models.relational import Asset, Event, MacroIndicator
from models.timeseries import TimeSeriesData


def seed_if_empty(relational_db: Session, timeseries_db: Session) -> None:
    """Insert deterministic sample records for local development."""

    existing_asset = relational_db.scalar(select(Asset.id).limit(1))
    if existing_asset is None:
        relational_db.add_all(
            [
                Asset(symbol="AAPL", name="Apple Inc.", asset_type="stock", exchange="NASDAQ"),
                Asset(symbol="MSFT", name="Microsoft Corp.", asset_type="stock", exchange="NASDAQ"),
                Asset(symbol="BTCUSD", name="Bitcoin", asset_type="crypto", exchange="CRYPTO"),
                Asset(symbol="ETHUSD", name="Ethereum", asset_type="crypto", exchange="CRYPTO"),
            ]
        )

    existing_macro = relational_db.scalar(select(MacroIndicator.id).limit(1))
    if existing_macro is None:
        now = datetime.now(UTC)
        relational_db.add_all(
            [
                MacroIndicator(indicator="gdp_growth", country="US", frequency="quarterly", value=2.4, timestamp=now),
                MacroIndicator(indicator="inflation", country="US", frequency="monthly", value=3.1, timestamp=now),
            ]
        )

    existing_events = relational_db.scalar(select(Event.id).limit(1))
    if existing_events is None:
        relational_db.add(
            Event(
                title="Central bank signals stable rates",
                category="macro_policy",
                region="Global",
                event_time=datetime.now(UTC),
                source="mock",
                sentiment_score=0.25,
            )
        )

    existing_ts = timeseries_db.scalar(select(TimeSeriesData.id).limit(1))
    if existing_ts is None:
        now = datetime.now(UTC)
        records: list[TimeSeriesData] = []
        for i in range(30):
            t = now - timedelta(hours=30 - i)
            records.extend(
                [
                    TimeSeriesData(asset_symbol="AAPL", metric="price", value=190 + i * 0.2, timestamp=t, source="seed"),
                    TimeSeriesData(asset_symbol="BTCUSD", metric="price", value=65000 + i * 20, timestamp=t, source="seed"),
                ]
            )
        timeseries_db.add_all(records)

    relational_db.commit()
    timeseries_db.commit()
