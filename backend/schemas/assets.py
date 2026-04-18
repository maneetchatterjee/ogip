from datetime import datetime

from pydantic import BaseModel, ConfigDict


class AssetCreate(BaseModel):
    symbol: str
    name: str
    asset_type: str
    exchange: str | None = None


class AssetRead(AssetCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
