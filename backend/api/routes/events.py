from datetime import datetime

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from core.database import get_relational_session
from models.relational import Event
from schemas.events import EventCreate, EventRead

router = APIRouter(prefix="/events", tags=["events"])


@router.get("", response_model=list[EventRead])
def list_events(
    category: str | None = None,
    region: str | None = None,
    start_at: datetime | None = None,
    end_at: datetime | None = None,
    db: Session = Depends(get_relational_session),
) -> list[Event]:
    """List events with filters."""

    query = select(Event)
    if category:
        query = query.where(Event.category == category)
    if region:
        query = query.where(Event.region == region)
    if start_at:
        query = query.where(Event.event_time >= start_at)
    if end_at:
        query = query.where(Event.event_time <= end_at)
    return list(db.scalars(query.order_by(Event.event_time.desc())))


@router.post("", response_model=EventRead)
def create_event(payload: EventCreate, db: Session = Depends(get_relational_session)) -> Event:
    """Create an event record."""

    row = Event(**payload.model_dump())
    db.add(row)
    db.commit()
    db.refresh(row)
    return row
