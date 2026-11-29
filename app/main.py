
from datetime import date
from contextlib import asynccontextmanager

from fastapi import (
    FastAPI,
    HTTPException,
    Query,
    Depends,
    status
)
from pydantic import BaseModel, Field
from sqlmodel import Session, select

from app.database import create_db_and_tables, get_session
from app.models import Train, User
from app.auth import router as auth_router, get_current_user
from app.bookings import router as booking_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(
    title="RailConnect API",
    description="Railway Booking Backend",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(auth_router)
app.include_router(booking_router)


# ----------------------------------
# ADMIN AUTHENTICATION
# ----------------------------------

def get_admin_user(
    current_user: User = Depends(get_current_user)
):
    if not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )

    return current_user


# ----------------------------------
# REQUEST AND RESPONSE MODELS
# ----------------------------------

class TrainCreate(BaseModel):
    train_number: int = Field(gt=0)
    train_name: str = Field(min_length=3, max_length=50)
    source: str = Field(min_length=2)
    destination: str = Field(min_length=2)
    journey_date: date
    fare: float = Field(gt=0)
    available_seats: int = Field(ge=0)


class TrainUpdate(TrainCreate):
    pass


class TrainResponse(BaseModel):
    train_number: int
    train_name: str
    source: str
    destination: str
    journey_date: date
    fare: float
    available_seats: int


# ----------------------------------
# HOME
# ----------------------------------

@app.get("/")
def home():
    return {
        "message": "Welcome to RailConnect"
    }


# ----------------------------------
# GET ALL ACTIVE TRAINS
# Public API: Login not required
# ----------------------------------

@app.get(
    "/trains",
    response_model=list[TrainResponse]
)
def get_trains(
    session: Session = Depends(get_session)
):
    statement = select(Train).where(
        Train.is_active == True
    )

    return session.exec(statement).all()


# ----------------------------------
# SEARCH ACTIVE TRAINS
# Public API: Login not required
# ----------------------------------

@app.get(
    "/trains/search",
    response_model=list[TrainResponse]
)
def search_trains(
    journey_date: date,
    source: str = Query(min_length=2),
    destination: str = Query(min_length=2),
    session: Session = Depends(get_session)
):
    statement = select(Train).where(
        Train.source.ilike(source),
        Train.destination.ilike(destination),
        Train.journey_date == journey_date,
        Train.is_active == True
    )

    return session.exec(statement).all()


# ----------------------------------
# GET ONE ACTIVE TRAIN
# Public API: Login not required
# ----------------------------------

@app.get(
    "/trains/{train_id}",
    response_model=TrainResponse
)
def get_train(
    train_id: int,
    session: Session = Depends(get_session)
):
    statement = select(Train).where(
        Train.train_number == train_id,
        Train.is_active == True
    )

    train = session.exec(statement).first()

    if not train:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Train not found"
        )

    return train


# ----------------------------------
# CREATE TRAIN
# Admin only
# ----------------------------------

@app.post(
    "/trains",
    response_model=TrainResponse,
    status_code=status.HTTP_201_CREATED
)
def create_train(
    train: TrainCreate,
    session: Session = Depends(get_session),
    admin: User = Depends(get_admin_user)
):
    statement = select(Train).where(
        Train.train_number == train.train_number
    )

    existing_train = session.exec(statement).first()

    if existing_train:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Train already exists"
        )

    db_train = Train(**train.model_dump())

    session.add(db_train)
    session.commit()
    session.refresh(db_train)

    return db_train


# ----------------------------------
# UPDATE TRAIN
# Admin only
# ----------------------------------

@app.put(
    "/trains/{train_id}",
    response_model=TrainResponse
)
def update_train(
    train_id: int,
    train: TrainUpdate,
    session: Session = Depends(get_session),
    admin: User = Depends(get_admin_user)
):
    statement = select(Train).where(
        Train.train_number == train_id,
        Train.is_active == True
    )

    db_train = session.exec(statement).first()

    if not db_train:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Active train not found"
        )

    duplicate_statement = select(Train).where(
        Train.train_number == train.train_number
    )

    duplicate_train = session.exec(
        duplicate_statement
    ).first()

    if (
        duplicate_train
        and duplicate_train.id != db_train.id
    ):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Another train already uses this train number"
        )

    updated_data = train.model_dump()

    for key, value in updated_data.items():
        setattr(db_train, key, value)

    session.add(db_train)
    session.commit()
    session.refresh(db_train)

    return db_train


# ----------------------------------
# DEACTIVATE TRAIN
# Admin only
# ----------------------------------

@app.delete("/trains/{train_id}")
def deactivate_train(
    train_id: int,
    session: Session = Depends(get_session),
    admin: User = Depends(get_admin_user)
):
    statement = select(Train).where(
        Train.train_number == train_id
    )

    train = session.exec(statement).first()

    if not train:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Train not found"
        )

    if not train.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Train is already deactivated"
        )

    train.is_active = False

    session.add(train)
    session.commit()
    session.refresh(train)

    return {
        "message": "Train deactivated successfully",
        "train_number": train.train_number,
        "is_active": train.is_active
    }
