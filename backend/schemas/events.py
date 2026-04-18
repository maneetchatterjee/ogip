from datetime import datetime

from pydantic import BaseModel, ConfigDict


class EventCreate(BaseModel):
    title: str
    category: str
    region: str | None = None
    event_time: datetime
    source: str = "api"
    url: str | None = None
    sentiment_score: float | None = None


class EventRead(EventCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
