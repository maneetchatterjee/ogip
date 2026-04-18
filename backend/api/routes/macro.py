from datetime import datetime

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from core.database import get_relational_session
from models.relational import MacroIndicator
from schemas.macro import MacroCreate, MacroRead

router = APIRouter(prefix="/macro", tags=["macro"])


@router.get("", response_model=list[MacroRead])
def list_macro(
    indicator: str | None = None,
    country: str | None = None,
    start_at: datetime | None = None,
    end_at: datetime | None = None,
    db: Session = Depends(get_relational_session),
) -> list[MacroIndicator]:
    """List macro indicators with filter support."""

    query = select(MacroIndicator)
    if indicator:
        query = query.where(MacroIndicator.indicator == indicator)
    if country:
        query = query.where(MacroIndicator.country == country)
    if start_at:
        query = query.where(MacroIndicator.timestamp >= start_at)
    if end_at:
        query = query.where(MacroIndicator.timestamp <= end_at)
    return list(db.scalars(query.order_by(MacroIndicator.timestamp.desc())))


@router.post("", response_model=MacroRead)
def create_macro(payload: MacroCreate, db: Session = Depends(get_relational_session)) -> MacroIndicator:
    """Create macro indicator row."""

    row = MacroIndicator(**payload.model_dump())
    db.add(row)
    db.commit()
    db.refresh(row)
    return row
