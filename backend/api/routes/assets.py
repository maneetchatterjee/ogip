from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from core.database import get_relational_session
from models.relational import Asset
from schemas.assets import AssetCreate, AssetRead

router = APIRouter(prefix="/assets", tags=["assets"])


@router.get("", response_model=list[AssetRead])
def list_assets(
    asset_type: str | None = Query(default=None),
    symbol: str | None = Query(default=None),
    db: Session = Depends(get_relational_session),
) -> list[Asset]:
    """List assets with optional filters."""

    query = select(Asset)
    if asset_type:
        query = query.where(Asset.asset_type == asset_type)
    if symbol:
        query = query.where(Asset.symbol == symbol.upper())
    return list(db.scalars(query.order_by(Asset.symbol)))


@router.post("", response_model=AssetRead)
def create_asset(payload: AssetCreate, db: Session = Depends(get_relational_session)) -> Asset:
    """Create a new asset."""

    asset = Asset(
        symbol=payload.symbol.upper(),
        name=payload.name,
        asset_type=payload.asset_type,
        exchange=payload.exchange,
    )
    db.add(asset)
    db.commit()
    db.refresh(asset)
    return asset
