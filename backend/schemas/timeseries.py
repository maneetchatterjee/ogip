from datetime import datetime

from pydantic import BaseModel, ConfigDict


class TimeSeriesCreate(BaseModel):
    asset_symbol: str
    metric: str
    value: float
    timestamp: datetime
    source: str = "api"


class TimeSeriesRead(TimeSeriesCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
