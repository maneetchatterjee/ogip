from datetime import datetime

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from core.database import get_timeseries_session
from models.timeseries import TimeSeriesData
from services.correlation import pearson_correlation, rolling_pearson

router = APIRouter(prefix="/correlation", tags=["correlation"])


@router.get("")
def get_correlation(
    left_symbol: str,
    right_symbol: str,
    metric: str = "price",
    start_at: datetime | None = None,
    end_at: datetime | None = None,
    rolling_window: int = 10,
    db: Session = Depends(get_timeseries_session),
) -> dict[str, object]:
    """Compute Pearson and rolling correlation between two symbols."""

    def load(symbol: str) -> dict[datetime, float]:
        query = select(TimeSeriesData).where(TimeSeriesData.asset_symbol == symbol.upper(), TimeSeriesData.metric == metric)
        if start_at:
            query = query.where(TimeSeriesData.timestamp >= start_at)
        if end_at:
            query = query.where(TimeSeriesData.timestamp <= end_at)
        rows = list(db.scalars(query.order_by(TimeSeriesData.timestamp.asc())))
        return {row.timestamp: row.value for row in rows}

    left = load(left_symbol)
    right = load(right_symbol)
    shared_timestamps = sorted(set(left) & set(right))

    aligned_left = [left[t] for t in shared_timestamps]
    aligned_right = [right[t] for t in shared_timestamps]

    pearson = pearson_correlation(aligned_left, aligned_right)
    rolling = rolling_pearson(shared_timestamps, aligned_left, aligned_right, max(rolling_window, 2)) if shared_timestamps else []

    return {
        "left_symbol": left_symbol.upper(),
        "right_symbol": right_symbol.upper(),
        "metric": metric,
        "aligned_points": len(shared_timestamps),
        "pearson": pearson,
        "rolling_window": max(rolling_window, 2),
        "rolling": [{"timestamp": item.timestamp.isoformat(), "value": item.value} for item in rolling],
    }
