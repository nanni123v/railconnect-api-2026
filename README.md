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

##13. Screenshots
<img width="1920" height="1080" alt="Screenshot 2026-11-30 023320" src="https://github.com/user-attachments/assets/5eb1edfd-98ad-4144-81a2-90ceabf1839d" />
<img width="1920" height="1080" alt="Screenshot 2026-11-30 025342" src="https://github.com/user-attachments/assets/e4071086-8952-455f-a0c8-d64b44170069" />
<img width="1920" height="1080" alt="Screenshot 2026-11-30 024709" src="https://github.com/user-attachments/assets/1e2b4d9c-4b2f-4ba0-b97d-d29c547ecb7c" />
<img width="1920" height="1080" alt="Screenshot 2026-11-30 024814" src="https://github.com/user-attachments/assets/c1c81d86-0a88-4aab-ac53-7a0b8f6b1809" />
<img width="1920" height="1080" alt="Screenshot 2026-11-30 024814" src="https://github.com/user-attachments/assets/422a1fb8-0ee4-41a0-9049-8d74ecdef6d2" />
<img width="1920" height="1080" alt="Screenshot 2026-11-30 024709" src="https://github.com/user-attachments/assets/f4d928a7-e928-403d-b2c1-807e39081916" />
<img width="1920" height="1080" alt="Screenshot 2026-11-30 023120" src="https://github.com/user-attachments/assets/71f1dc06-7b29-4cbe-970e-10c24eb35da5" />
<img width="1920" height="1080" alt="Screenshot 2026-11-30 022940" src="https://github.com/user-attachments/assets/d4fa70e1-cf4c-4ce1-9404-ae0de1bde47e" />
<img width="1920" height="1080" alt="Screenshot 2026-11-30 022834" src="https://github.com/user-attachments/assets/19037fe7-0b03-4755-b2eb-7ed09fb49a4c" />
<img width="1920" height="1080" alt="Screenshot 2026-11-30 022714" src="https://github.com/user-attachments/assets/ce660
<img width="1920" height="1080" alt="Screenshot 2026-11-30 023320" src="https://github.com/user-attachments/assets/5ef3efe8-712c-466e-a8b9-faaefcfc1d47" />
ac8-5b0e-4710-ac85-4bea086fcc79" />
<img width="1920" height="1080" alt="Screenshot 2026-11-30 022607" src="https://github.com/user-attachments/assets/59f3e36a-ebd8-4500-ace1-d5e8b0cbbcd8" />
<img width="1920" height="1080" alt="Screenshot 2026-11-30 022553" src="https://github.com/user-attachments/assets/0ab20f63-1581-492a-a772-54fbc86ad12b" />
<img width="1920" height="1080" alt="Screenshot 2026-11-30 022354" src="https://github.com/user-attachments/assets/cf31f3af-48e4-4b88-b6da-b0194dedf66f" />


<img width="1920" height="1080" alt="Screenshot 2026-11-30 022843" src="https://github.com/user-attachments/assets/2d4431a1-9b81-4ec8-8997-2c63ffb45a1d" />





