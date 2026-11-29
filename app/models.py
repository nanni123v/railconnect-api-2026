
from datetime import date, datetime, timezone
from typing import Optional

from sqlmodel import SQLModel, Field


class Train(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    train_number: int = Field(unique=True, index=True)
    train_name: str
    source: str
    destination: str
    journey_date: date
    fare: float = Field(gt=0)
    available_seats: int = Field(ge=0)
    is_active: bool = Field(default=True)


class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    full_name: str
    email: str = Field(unique=True, index=True)
    hashed_password: str
    is_admin: bool = Field(default=False)
    is_active: bool = Field(default=True)


class Booking(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    pnr: str = Field(unique=True, index=True)
    user_id: int = Field(foreign_key="user.id", index=True)
    train_id: int = Field(foreign_key="train.id", index=True)

    passenger_name: str = Field(min_length=3, max_length=100)
    seats_booked: int = Field(default=1, gt=0)
    status: str = Field(default="CONFIRMED")

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
