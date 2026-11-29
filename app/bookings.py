
import secrets
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy import update
from sqlmodel import Session, select

from app.database import get_session
from app.models import Booking, Train, User
from app.auth import get_current_user


router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"]
)


# ----------------------------------
# BOOKING REQUEST
# ----------------------------------

class BookingCreate(BaseModel):
    train_number: int = Field(gt=0)
    passenger_name: str = Field(min_length=3, max_length=100)
    seats_booked: int = Field(default=1, gt=0)


# ----------------------------------
# BOOKING RESPONSE
# ----------------------------------

class BookingResponse(BaseModel):
    pnr: str
    user_id: int
    train_id: int
    passenger_name: str
    seats_booked: int
    status: str
    created_at: datetime


# ----------------------------------
# GENERATE UNIQUE PNR
# ----------------------------------

def generate_unique_pnr(session: Session) -> str:
    while True:
        pnr = "RC" + secrets.token_hex(4).upper()

        existing = session.exec(
            select(Booking).where(Booking.pnr == pnr)
        ).first()

        if not existing:
            return pnr


# ----------------------------------
# CREATE BOOKING
# ----------------------------------

@router.post(
    "",
    response_model=BookingResponse,
    status_code=status.HTTP_201_CREATED
)
def create_booking(
    booking_data: BookingCreate,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    # Find the requested active train
    train = session.exec(
        select(Train).where(
            Train.train_number == booking_data.train_number,
            Train.is_active == True
        )
    ).first()

    if not train:
        raise HTTPException(
            status_code=404,
            detail="Active train not found"
        )

    # Atomically reduce seats only if enough seats remain
    seat_update = update(Train).where(
        Train.id == train.id,
        Train.is_active == True,
        Train.available_seats >= booking_data.seats_booked
    ).values(
        available_seats=(
            Train.available_seats - booking_data.seats_booked
        )
    )

    try:
        result = session.exec(seat_update)

        if result.rowcount != 1:
            session.rollback()
            raise HTTPException(
                status_code=400,
                detail="Not enough seats available"
            )

        pnr = generate_unique_pnr(session)

        new_booking = Booking(
            pnr=pnr,
            user_id=current_user.id,
            train_id=train.id,
            passenger_name=booking_data.passenger_name,
            seats_booked=booking_data.seats_booked,
            status="CONFIRMED",
            created_at=datetime.now(timezone.utc)
        )

        session.add(new_booking)
        session.commit()
        session.refresh(new_booking)

        return new_booking

    except HTTPException:
        raise

    except Exception:
        session.rollback()
        raise HTTPException(
            status_code=500,
            detail="Booking could not be completed"
        )


# ----------------------------------
# GET MY BOOKINGS
# ----------------------------------

@router.get(
    "/my-bookings",
    response_model=list[BookingResponse]
)
def get_my_bookings(
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    statement = select(Booking).where(
        Booking.user_id == current_user.id
    )

    return session.exec(statement).all()


# ----------------------------------
# CANCEL BOOKING
# ----------------------------------

@router.delete("/{pnr}")
def cancel_booking(
    pnr: str,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    booking = session.exec(
        select(Booking).where(
            Booking.pnr == pnr,
            Booking.user_id == current_user.id
        )
    ).first()

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    if booking.status != "CONFIRMED":
        raise HTTPException(
            status_code=400,
            detail="Booking is already cancelled"
        )

    # Change status only if it is still CONFIRMED
    booking_update = update(Booking).where(
        Booking.id == booking.id,
        Booking.user_id == current_user.id,
        Booking.status == "CONFIRMED"
    ).values(
        status="CANCELLED"
    )

    try:
        result = session.exec(booking_update)

        if result.rowcount != 1:
            session.rollback()
            raise HTTPException(
                status_code=400,
                detail="Booking is already cancelled"
            )

        # Release the seats exactly once
        train_update = update(Train).where(
            Train.id == booking.train_id
        ).values(
            available_seats=(
                Train.available_seats + booking.seats_booked
            )
        )

        session.exec(train_update)
        session.commit()

        return {
            "message": "Booking cancelled successfully",
            "pnr": booking.pnr,
            "status": "CANCELLED",
            "seats_released": booking.seats_booked
        }

    except HTTPException:
        raise

    except Exception:
        session.rollback()
        raise HTTPException(
            status_code=500,
            detail="Booking cancellation failed"
        )
