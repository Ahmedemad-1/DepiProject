"""Reservation creation, privacy, and status management."""

from datetime import date, datetime, time
from zoneinfo import ZoneInfo

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_current_user
from app.models import Reservation, User
from app.routers.settings import load_settings
from app.schemas import ReservationCreate, ReservationOut, ReservationUpdate


router = APIRouter(tags=["reservations"])
RESTAURANT_TIMEZONE = ZoneInfo("Africa/Cairo")


def _get_reservation(db: Session, reservation_id: int) -> Reservation:
    reservation = db.get(Reservation, reservation_id)
    if reservation is None:
        raise HTTPException(status_code=404, detail="Reservation not found")
    return reservation


@router.post(
    "/reservations", response_model=ReservationOut, status_code=status.HTTP_201_CREATED
)
def create_reservation(
    payload: ReservationCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    restaurant_now = datetime.now(RESTAURANT_TIMEZONE)
    if payload.date < restaurant_now.date():
        raise HTTPException(status_code=400, detail="Choose today or a future date")

    try:
        opening_hours = load_settings(db)["openingHours"]
        requested_time = time.fromisoformat(payload.time)
        opening = time.fromisoformat(opening_hours["open"])
        closing = time.fromisoformat(opening_hours["close"])
    except ValueError:
        raise HTTPException(status_code=400, detail="Enter a valid time in HH:MM format") from None

    if not opening <= requested_time <= closing:
        raise HTTPException(status_code=400, detail="Choose a time within opening hours")
    if (
        payload.date == restaurant_now.date()
        and requested_time < restaurant_now.time().replace(tzinfo=None)
    ):
        raise HTTPException(status_code=400, detail="Choose a future reservation time")
    normalized_time = requested_time.strftime("%H:%M")

    duplicate = db.scalar(
        select(Reservation).where(
            Reservation.user_id == user.id,
            Reservation.date == payload.date.isoformat(),
            Reservation.time == normalized_time,
            Reservation.status == "pending",
        )
    )
    if duplicate:
        raise HTTPException(
            status_code=409,
            detail="You already have a pending reservation at that date and time",
        )

    reservation = Reservation(
        user_id=user.id,
        date=payload.date.isoformat(),
        time=normalized_time,
        party_size=payload.partySize,
        phone=payload.phone,
        note=payload.note,
        status="pending",
    )
    db.add(reservation)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="You already have a pending reservation at that date and time",
        ) from None
    db.refresh(reservation)
    return ReservationOut.model_validate(reservation)


@router.get("/reservations", response_model=list[ReservationOut])
def list_reservations(
    db: Session = Depends(get_db), user: User = Depends(get_current_user)
):
    statement = select(Reservation).order_by(Reservation.date, Reservation.time)
    if user.role != "admin":
        statement = statement.where(Reservation.user_id == user.id)
    reservations = db.scalars(statement).all()
    return [ReservationOut.model_validate(item) for item in reservations]


@router.patch("/reservations/{reservation_id}", response_model=ReservationOut)
def update_reservation(
    reservation_id: int,
    payload: ReservationUpdate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    reservation = _get_reservation(db, reservation_id)
    if user.role == "admin":
        if reservation.status != "pending":
            raise HTTPException(status_code=409, detail="Only pending reservations can be updated")
    elif reservation.user_id == user.id and payload.status == "cancelled":
        if reservation.status != "pending":
            raise HTTPException(status_code=409, detail="Only pending reservations can be cancelled")
    else:
        raise HTTPException(status_code=403, detail="You cannot update this reservation")

    reservation.status = payload.status
    db.commit()
    db.refresh(reservation)
    return ReservationOut.model_validate(reservation)
