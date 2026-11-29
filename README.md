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

---

# Project Screenshots

The following screenshots demonstrate the working features of the RailConnect Railway Booking Backend.

## 1. API Documentation

FastAPI Swagger UI showing available API endpoints.

![API Documentation](c:\Users\dell\OneDrive\Pictures\Screenshots\Screenshot 2026-11-30 022354.png)
(![alt text](<Screenshot 2026-11-30 022553.png>))
(![alt text](<Screenshot 2026-11-29 142721-1.png>))

## 2. User Authentication

User registration and login APIs with JWT authentication.

![User Authentication](c:\Users\dell\OneDrive\Pictures\Screenshots\Screenshot 2026-11-30 022714.png)
(![alt text](<Screenshot 2026-11-30 022834.png>))

## 3. Admin Train Management

Admin adding and managing railway train details.

![Train Management](c:\Users\dell\OneDrive\Pictures\Screenshots\Screenshot 2026-11-30 022940.png)

## 4. Train Search

Searching trains by source, destination and journey date.

![Train Search](c:\Users\dell\OneDrive\Pictures\Screenshots\Screenshot 2026-11-30 023120.png)

## 5. Ticket Booking

Successful ticket booking with a unique PNR.

![Ticket Booking]![alt text](<Screenshot 2026-11-30 024709.png>)

## 6. Ticket Cancellation

Successful cancellation and seat restoration.

![Ticket Cancellation]![alt text](<Screenshot 2026-11-30 024814.png>)

## 7. Automated Testing

Pytest results showing successful automated API tests.

![alt text](<Screenshot 2026-11-30 023320.png>)
