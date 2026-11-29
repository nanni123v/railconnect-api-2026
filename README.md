# 🚆 RailConnect – Railway Booking Backend

**RailConnect** is a Railway Ticket Booking REST API developed using FastAPI and Python. It provides user authentication, train management, train search, ticket booking, PNR generation, booking history and ticket cancellation.

The project demonstrates backend development concepts including REST APIs, JWT authentication, database management, password hashing and automated testing.

## 1. Project Objectives

- Develop a railway ticket booking backend.
- Implement secure user registration and login.
- Provide train search by source, destination and journey date.
- Allow administrators to manage train information.
- Enable users to book and cancel railway tickets.
- Maintain booking history and seat availability.

## 2. Features

### User Authentication
- User registration and login.
- Password hashing using bcrypt.
- JWT-based authentication.
- Protected user profile API.
- Forgot password and reset password functionality.

### Train Management
- Add new trains (Admin only).
- Update train details (Admin only).
- Deactivate trains (Admin only).
- View active trains.
- Search trains by source, destination and journey date.

### Ticket Booking
- Book railway tickets.
- Generate unique PNR numbers.
- Book multiple seats.
- View personal booking history.
- Cancel confirmed bookings.
- Restore seats after cancellation.
- Prevent repeated seat release during cancellation.

### Security
- Password hashing.
- JWT authentication.
- Admin-only authorization.
- User-specific booking access.
- Environment-based JWT secret configuration.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming language |
| FastAPI | Backend REST API framework |
| SQLModel | Database ORM |
| SQLite | Database |
| Pydantic | Data validation |
| JWT | Authentication |
| bcrypt | Password hashing |
| Pytest | Automated testing |
| HTTPX | API testing |

## 4. Project Structure

```text
RailConnect/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── auth.py
│   ├── bookings.py
│   ├── database.py
│   └── models.py
│
├── tests/
│   └── test_main.py
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## 5. Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/nanni123v/railconnect-api-2026.git
cd railconnect-api-2026
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

Configure:

```dotenv
SECRET_KEY=your-strong-random-secret
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DATABASE_URL=sqlite:///./railconnect.db
```

Keep the actual `.env` file private. Never upload secrets to GitHub.

## 6. Run the Application

Start the FastAPI development server:

```bash
python -m uvicorn app.main:app --reload
```

Application URL:

http://127.0.0.1:8000

Swagger API Documentation:

http://127.0.0.1:8000/docs

## 7. API Endpoints

### Authentication APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Authenticate user |
| GET | `/auth/me` | Get logged-in user profile |
| POST | `/auth/forgot-password` | Generate password reset token |
| POST | `/auth/reset-password` | Reset user password |

### Train APIs

| Method | Endpoint | Description |
|---|---|---|
| GET | `/trains` | Get all active trains |
| GET | `/trains/search` | Search trains |
| GET | `/trains/{train_id}` | Get train details |
| POST | `/trains` | Add a train (Admin only) |
| PUT | `/trains/{train_id}` | Update a train (Admin only) |
| DELETE | `/trains/{train_id}` | Deactivate a train (Admin only) |

### Booking APIs

| Method | Endpoint | Description |
|---|---|---|
| POST | `/bookings` | Book a ticket |
| GET | `/bookings/my-bookings` | View personal bookings |
| DELETE | `/bookings/{pnr}` | Cancel a booking |

## 8. Database Models

The application uses three main database models:

### User
Stores user information, email, hashed password and account role.

### Train
Stores train number, name, source, destination, journey date, fare, available seats and active status.

### Booking
Stores PNR, user ID, train ID, passenger name, number of seats, booking status and creation timestamp.

## 9. Automated Testing

The project uses Pytest and FastAPI TestClient.

Run tests:

```bash
python -m pytest -v
```

### Current Test Coverage

| Test Case | Result |
|---|---|
| User registration | PASS |
| Duplicate registration | PASS |
| Successful login | PASS |
| Invalid login | PASS |
| Authentication protection | PASS |
| Admin authorization | PASS |
| Train search | PASS |
| Booking and cancellation | PASS |

**Latest test result: 8 passed, 0 failed.**

## 10. Security Notes

- Passwords are stored as bcrypt hashes.
- Protected endpoints require JWT authentication.
- Administrative train operations require admin authorization.
- JWT secret is configured through environment variables.
- Password reset currently returns a reset token for development and demonstration purposes. Production deployment should deliver reset tokens through a verified email service.

## 11. Future Enhancements

- Email-based password reset.
- Online payment gateway integration.
- Train routes with multiple intermediate stations.
- Seat selection and coach management.
- Frontend application.
- Cloud deployment.
- Booking notifications.

## 12. Project Repository

GitHub Repository:

https://github.com/nanni123v/railconnect-api-2026

Project: RailConnect – Railway Booking Backend
Framework: FastAPI
Language: Python
Database: SQLite