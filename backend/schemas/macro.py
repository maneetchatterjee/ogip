from datetime import datetime

from pydantic import BaseModel, ConfigDict


class MacroCreate(BaseModel):
    indicator: str
    country: str
    frequency: str = "quarterly"
    value: float
    timestamp: datetime
    source: str = "api"


class MacroRead(MacroCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
