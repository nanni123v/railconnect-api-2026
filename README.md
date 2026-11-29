# RailConnect — Railway Booking Backend

A Railway Booking REST API built using FastAPI, SQLModel and SQLite.

## Features

- User registration and login
- Password hashing using bcrypt
- JWT authentication
- User profile endpoint
- Forgot password and reset password
- Admin-only train management
- Train search by source, destination and journey date
- Railway ticket booking with unique PNR
- Booking history
- Ticket cancellation and seat restoration
- Automated API tests using pytest

## Technology Stack

- Python 3.12
- FastAPI
- SQLModel
- SQLite
- Pydantic
- JWT
- bcrypt
- Pytest
- HTTPX

## Project Setup

Clone the repository:

```bash
git clone https://github.com/nanni123v/railconnect-api-2026.git
cd railconnect-api-2026
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure environment variables using `.env.example` as a reference.

Run the server:

```bash
python -m uvicorn app.main:app --reload
```

Open Swagger documentation:

http://127.0.0.1:8000/docs

## Main API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /auth/register | Register user |
| POST | /auth/login | Login |
| GET | /auth/me | User profile |
| POST | /auth/forgot-password | Generate reset token |
| POST | /auth/reset-password | Reset password |
| GET | /trains | List active trains |
| GET | /trains/search | Search trains |
| GET | /trains/{train_id} | Get train |
| POST | /trains | Add train (admin) |
| PUT | /trains/{train_id} | Update train (admin) |
| DELETE | /trains/{train_id} | Deactivate train (admin) |
| POST | /bookings | Create booking |
| GET | /bookings/my-bookings | Booking history |
| DELETE | /bookings/{pnr} | Cancel booking |

## Run Automated Tests

```bash
python -m pytest -v
```

## Test Results

The current automated test suite contains 8 passing tests covering registration, login, authentication, admin authorization, train search, booking, cancellation and seat restoration.

## Important Security Note

The password reset endpoint currently returns a reset token for development and demonstration purposes. A production application should deliver reset tokens through a verified email channel.

Use a strong secret key and keep real environment variables private.

## Repository

https://github.com/nanni123v/railconnect-api-2026