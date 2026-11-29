
from datetime import date
from fastapi import Depends
from sqlmodel import Session

from app.database import get_session

from fastapi import FastAPI, HTTPException, Query, status
from pydantic import BaseModel, Field
from contextlib import asynccontextmanager
from app.database import create_db_and_tables
from app.models import Train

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



# Temporary fictional train data
trains = {
    12001: {
        "train_number": 12001,
        "train_name": "Shatabdi Express",
        "source": "New Delhi",
        "destination": "Kanpur",
        "journey_date": date(2026, 12, 1),
        "fare": 750,
        "available_seats": 50
    },
    12002: {
        "train_number": 12002,
        "train_name": "Vande Bharat",
        "source": "New Delhi",
        "destination": "Kanpur",
        "journey_date": date(2026, 12, 1),
        "fare": 950,
        "available_seats": 30
    },
    12003: {
        "train_number": 12003,
        "train_name": "Rajdhani Express",
        "source": "New Delhi",
        "destination": "Mumbai",
        "journey_date": date(2026, 12, 1),
        "fare": 1500,
        "available_seats": 0
    }
}


# Request model
class TrainCreate(BaseModel):
    train_number: int = Field(gt=0)
    train_name: str = Field(min_length=3, max_length=50)
    source: str = Field(min_length=2)
    destination: str = Field(min_length=2)
    journey_date: date
    fare: float = Field(gt=0)
    available_seats: int = Field(ge=0)


# Response model
class TrainResponse(BaseModel):
    train_number: int
    train_name: str
    source: str
    destination: str
    journey_date: date
    fare: float
    available_seats: int


@app.get("/")
def home():
    return {"message": "Welcome to RailConnect"}


# Search route: keep it BEFORE /trains/{train_id}
@app.get("/trains/search", response_model=list[TrainResponse])
def search_trains(
    journey_date: date,
    source: str = Query(min_length=2),
    destination: str = Query(min_length=2)
    
):
    results = []

    for train in trains.values():

        if (
            train["source"].lower() == source.lower()
            and train["destination"].lower() == destination.lower()
            and train["journey_date"] == journey_date
        ):
            results.append(train)

    return results


# Get all trains
@app.get("/trains", response_model=list[TrainResponse])
def get_trains():
    return list(trains.values())


# Get one train
@app.get("/trains/{train_id}", response_model=TrainResponse)
def get_train(train_id: int):

    if train_id not in trains:
        raise HTTPException(
            status_code=404,
            detail="Train not found"
        )

    return trains[train_id]


# Add a train
@app.post(
    "/trains",
    response_model=TrainResponse,
    status_code=status.HTTP_201_CREATED
)
def create_train(train: TrainCreate):

    if train.train_number in trains:
        raise HTTPException(
            status_code=409,
            detail="Train already exists"
        )

    trains[train.train_number] = train.model_dump()

    return trains[train.train_number]

# Add a train (Temporary Dictionary API)
@app.post(
    "/trains",
    response_model=TrainResponse,
    status_code=status.HTTP_201_CREATED
)
def create_train(train: TrainCreate):

    if train.train_number in trains:
        raise HTTPException(
            status_code=409,
            detail="Train already exists"
        )

    trains[train.train_number] = train.model_dump()

    return trains[train.train_number]


# Add a train (SQLite Database API)
@app.post(
    "/db/trains",
    response_model=TrainResponse,
    status_code=status.HTTP_201_CREATED
)
def create_train_in_database(
    train: TrainCreate,
    session: Session = Depends(get_session)
):
    db_train = Train(**train.model_dump())

    session.add(db_train)
    session.commit()
    session.refresh(db_train)

    return db_train

