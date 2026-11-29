
from datetime import date

import pytest
from fastapi.testclient import TestClient
from sqlmodel import SQLModel, Session, create_engine, select
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import get_session
from app.models import User


@pytest.fixture
def test_app():
    # Separate temporary database for testing
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )

    SQLModel.metadata.create_all(test_engine)

    def get_test_session():
        with Session(test_engine) as session:
            yield session

    app.dependency_overrides[get_session] = get_test_session

    client = TestClient(app)

    yield client, test_engine

    app.dependency_overrides.clear()
    SQLModel.metadata.drop_all(test_engine)
    test_engine.dispose()


def register_user(client, email="test@example.com"):
    return client.post(
        "/auth/register",
        json={
            "full_name": "Test User",
            "email": email,
            "password": "TestPass123"
        }
    )


def login_user(client, email="test@example.com"):
    response = client.post(
        "/auth/login",
        json={
            "email": email,
            "password": "TestPass123"
        }
    )

    assert response.status_code == 200
    return response.json()["access_token"]


def make_admin(engine, email="test@example.com"):
    with Session(engine) as session:
        user = session.exec(
            select(User).where(User.email == email)
        ).first()

        user.is_admin = True
        session.add(user)
        session.commit()


def create_test_train(client, token):
    return client.post(
        "/trains",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "train_number": 12953,
            "train_name": "RailConnect Express",
            "source": "Delhi",
            "destination": "Lucknow",
            "journey_date": "2026-12-01",
            "fare": 900,
            "available_seats": 100
        }
    )


def test_user_registration(test_app):
    client, engine = test_app

    response = register_user(client)

    assert response.status_code == 201
    assert response.json()["email"] == "test@example.com"


def test_duplicate_registration(test_app):
    client, engine = test_app

    register_user(client)
    response = register_user(client)

    assert response.status_code == 409


def test_successful_login(test_app):
    client, engine = test_app

    register_user(client)
    response = client.post(
        "/auth/login",
        json={
            "email": "test@example.com",
            "password": "TestPass123"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()


def test_invalid_login(test_app):
    client, engine = test_app

    register_user(client)

    response = client.post(
        "/auth/login",
        json={
            "email": "test@example.com",
            "password": "WrongPassword"
        }
    )

    assert response.status_code == 401


def test_profile_requires_authentication(test_app):
    client, engine = test_app

    response = client.get("/auth/me")

    assert response.status_code == 401


def test_non_admin_cannot_add_train(test_app):
    client, engine = test_app

    register_user(client)
    token = login_user(client)

    response = create_test_train(client, token)

    assert response.status_code == 403


def test_train_search(test_app):
    client, engine = test_app

    register_user(client)
    make_admin(engine)
    token = login_user(client)

    create_response = create_test_train(client, token)
    assert create_response.status_code == 201

    response = client.get(
        "/trains/search",
        params={
            "source": "Delhi",
            "destination": "Lucknow",
            "journey_date": "2026-12-01"
        }
    )

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_booking_and_cancellation(test_app):
    client, engine = test_app

    register_user(client)
    make_admin(engine)
    token = login_user(client)

    train_response = create_test_train(client, token)
    assert train_response.status_code == 201

    headers = {"Authorization": f"Bearer {token}"}

    # Create booking
    booking_response = client.post(
        "/bookings",
        headers=headers,
        json={
            "train_number": 12953,
            "passenger_name": "Test Passenger",
            "seats_booked": 2
        }
    )

    assert booking_response.status_code == 201

    pnr = booking_response.json()["pnr"]

    # Check booking history
    history_response = client.get(
        "/bookings/my-bookings",
        headers=headers
    )

    assert history_response.status_code == 200
    assert len(history_response.json()) == 1

    # Check seats deducted
    train_response = client.get("/trains/12953")
    assert train_response.json()["available_seats"] == 98

    # Cancel booking
    cancel_response = client.delete(
        f"/bookings/{pnr}",
        headers=headers
    )

    assert cancel_response.status_code == 200
    assert cancel_response.json()["status"] == "CANCELLED"
    assert cancel_response.json()["seats_released"] == 2

    # Verify seats restored
    train_response = client.get("/trains/12953")
    assert train_response.json()["available_seats"] == 100

    # Double cancellation must fail
    second_cancel = client.delete(
        f"/bookings/{pnr}",
        headers=headers
    )

    assert second_cancel.status_code == 400
