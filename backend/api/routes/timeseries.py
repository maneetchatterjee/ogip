from collections import defaultdict
from datetime import datetime, timedelta

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from core.database import get_timeseries_session
from models.timeseries import TimeSeriesData
from schemas.timeseries import TimeSeriesCreate, TimeSeriesRead

router = APIRouter(prefix="/timeseries", tags=["timeseries"])


@router.get("", response_model=list[TimeSeriesRead] | dict[str, float | str])
def query_timeseries(
    asset_symbol: str,
    metric: str = "price",
    start_at: datetime | None = None,
    end_at: datetime | None = None,
    aggregation: str = "none",
    bucket_minutes: int = 60,
    db: Session = Depends(get_timeseries_session),
) -> list[TimeSeriesData] | dict[str, float | str]:
    """Query time-series points with optional aggregation."""

    query = select(TimeSeriesData).where(TimeSeriesData.asset_symbol == asset_symbol.upper(), TimeSeriesData.metric == metric)
    if start_at:
        query = query.where(TimeSeriesData.timestamp >= start_at)
    if end_at:
        query = query.where(TimeSeriesData.timestamp <= end_at)

    points = list(db.scalars(query.order_by(TimeSeriesData.timestamp.asc())))

    if aggregation == "none":
        return points

    values = [p.value for p in points]
    if not values:
        return {"aggregation": aggregation, "value": 0.0}

    if aggregation == "avg":
        return {"aggregation": "avg", "value": sum(values) / len(values)}
    if aggregation == "sum":
        return {"aggregation": "sum", "value": sum(values)}
    if aggregation == "trend":
        trend = "flat"
        if len(values) > 1:
            delta = values[-1] - values[0]
            if delta > 0:
                trend = "up"
            elif delta < 0:
                trend = "down"
        return {"aggregation": "trend", "value": float(values[-1]), "trend": trend}

    if aggregation == "bucket_avg":
        grouped: dict[datetime, list[float]] = defaultdict(list)
        for point in points:
            minute_bucket = point.timestamp.replace(second=0, microsecond=0)
            minute_bucket = minute_bucket - timedelta(minutes=minute_bucket.minute % bucket_minutes)
            grouped[minute_bucket].append(point.value)
        return [
            TimeSeriesRead(
                id=index + 1,
                asset_symbol=asset_symbol.upper(),
                metric=f"{metric}_avg",
                value=sum(bucket_values) / len(bucket_values),
                timestamp=bucket,
                source="computed",
            )
            for index, (bucket, bucket_values) in enumerate(sorted(grouped.items(), key=lambda item: item[0]))
        ]

    return {"aggregation": aggregation, "value": 0.0}


@router.post("", response_model=TimeSeriesRead)
def create_timeseries(payload: TimeSeriesCreate, db: Session = Depends(get_timeseries_session)) -> TimeSeriesData:
    """Insert a time-series point."""

    row = TimeSeriesData(
        asset_symbol=payload.asset_symbol.upper(),
        metric=payload.metric,
        value=payload.value,
        timestamp=payload.timestamp,
        source=payload.source,
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    return row
