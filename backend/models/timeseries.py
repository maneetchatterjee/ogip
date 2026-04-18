from datetime import datetime

from sqlalchemy import DateTime, Float, Index, Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class TimeseriesBase(DeclarativeBase):
    """Base class for time-series models."""


class TimeSeriesData(TimeseriesBase):
    """Time-series measurements for assets and indicators."""

    __tablename__ = "time_series_data"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    asset_symbol: Mapped[str] = mapped_column(String(32), index=True)
    metric: Mapped[str] = mapped_column(String(64), index=True)
    value: Mapped[float] = mapped_column(Float)
    timestamp: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    source: Mapped[str] = mapped_column(String(128), default="mock")

    __table_args__ = (
        Index("ix_timeseries_asset_metric_time", "asset_symbol", "metric", "timestamp"),
    )
