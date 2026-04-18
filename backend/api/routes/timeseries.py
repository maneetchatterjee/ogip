from collections import defaultdict
from datetime import datetime, timedelta

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from core.database import get_timeseries_session
from models.timeseries import TimeSeriesData
from schemas.timeseries import TimeSeriesCreate, TimeSeriesRead

router = APIRouter(prefix="/timeseries", tags=["timeseries"])


def _base_aggregation_response(asset_symbol: str, metric: str, aggregation: str) -> dict[str, object]:
    return {
        "asset_symbol": asset_symbol.upper(),
        "metric": metric,
        "aggregation": aggregation,
        "value": 0.0,
        "trend": None,
        "points": [],
    }


@router.get("", response_model=list[TimeSeriesRead])
def query_timeseries(
    asset_symbol: str,
    metric: str = "price",
    start_at: datetime | None = None,
    end_at: datetime | None = None,
    db: Session = Depends(get_timeseries_session),
) -> list[TimeSeriesData]:
    """Query raw time-series points."""

    query = select(TimeSeriesData).where(TimeSeriesData.asset_symbol == asset_symbol.upper(), TimeSeriesData.metric == metric)
    if start_at:
        query = query.where(TimeSeriesData.timestamp >= start_at)
    if end_at:
        query = query.where(TimeSeriesData.timestamp <= end_at)
    return list(db.scalars(query.order_by(TimeSeriesData.timestamp.asc())))


@router.get("/aggregate")
def aggregate_timeseries(
    asset_symbol: str,
    metric: str = "price",
    start_at: datetime | None = None,
    end_at: datetime | None = None,
    aggregation: str = "avg",
    bucket_minutes: int = 60,
    db: Session = Depends(get_timeseries_session),
) -> dict[str, object]:
    """Aggregate time-series points with a consistent response schema."""

    query = select(TimeSeriesData).where(TimeSeriesData.asset_symbol == asset_symbol.upper(), TimeSeriesData.metric == metric)
    if start_at:
        query = query.where(TimeSeriesData.timestamp >= start_at)
    if end_at:
        query = query.where(TimeSeriesData.timestamp <= end_at)

    points = list(db.scalars(query.order_by(TimeSeriesData.timestamp.asc())))

    values = [p.value for p in points]
    response = _base_aggregation_response(asset_symbol, metric, aggregation)
    if not values:
        return response

    if aggregation == "avg":
        response["value"] = sum(values) / len(values)
        return response
    if aggregation == "sum":
        response["value"] = sum(values)
        return response
    if aggregation == "trend":
        trend = "flat"
        if len(values) > 1:
            delta = values[-1] - values[0]
            if delta > 0:
                trend = "up"
            elif delta < 0:
                trend = "down"
        response["value"] = float(values[-1])
        response["trend"] = trend
        return response

    if aggregation == "bucket_avg":
        grouped: dict[datetime, list[float]] = defaultdict(list)
        for point in points:
            minute_bucket = point.timestamp.replace(second=0, microsecond=0)
            minute_bucket = minute_bucket - timedelta(minutes=minute_bucket.minute % bucket_minutes)
            grouped[minute_bucket].append(point.value)
        response["points"] = [
            {
                "timestamp": bucket.isoformat(),
                "value": sum(bucket_values) / len(bucket_values),
            }
            for bucket, bucket_values in sorted(grouped.items(), key=lambda item: item[0])
        ]
        return response

    return response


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
