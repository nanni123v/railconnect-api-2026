
from datetime import date
from typing import Optional

from sqlmodel import SQLModel, Field


class Train(SQLModel, table=True):

    id: Optional[int] = Field(
        default=None,
        primary_key=True
    )

    train_number: int = Field(
        unique=True,
        index=True
    )

    train_name: str
    source: str
    destination: str
    journey_date: date
    fare: float = Field(gt=0)
    available_seats: int = Field(ge=0)
