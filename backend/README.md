# Next Workout - Backend API

FastAPI backend for the Next Workout mobile application.

## Tech Stack

- **Framework:** FastAPI
- **Database:** SQLite (development) / PostgreSQL (production)
- **Authentication:** JWT with Phone + OTP
- **Python Version:** 3.9+

## Project Structure

```
backend/
├── app/
│   ├── api/
│   │   └── v1/
│   │       └── endpoints/       # API route handlers
│   ├── core/                    # Core configuration
│   │   ├── config.py           # Settings
│   │   └── security.py         # JWT, password hashing
│   ├── db/                     # Database
│   │   └── base.py            # Database setup
│   ├── models/                 # SQLAlchemy models
│   ├── schemas/                # Pydantic schemas
│   ├── services/               # Business logic
│   ├── utils/                  # Utility functions
│   └── main.py                 # FastAPI app
├── tests/                      # Test files
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables
└── README.md                   # This file
```

## Setup Instructions

### 1. Create Virtual Environment

```bash
cd backend
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Copy `.env.example` to `.env` and update the values:

```bash
cp .env.example .env
```

### 4. Run the Server

```bash
# Development mode with auto-reload
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Or use:
python -m uvicorn app.main:app --reload
```

The API will be available at:
- **API:** http://localhost:8000
- **API Docs (Swagger):** http://localhost:8000/docs
- **API Docs (ReDoc):** http://localhost:8000/redoc

## API Endpoints

### Health Check
- `GET /` - Root endpoint
- `GET /health` - Health check

### Authentication (Coming Soon)
- `POST /api/v1/auth/send-otp` - Send OTP
- `POST /api/v1/auth/verify-otp` - Verify OTP and login
- `POST /api/v1/auth/refresh-token` - Refresh token

### Users (Coming Soon)
- `GET /api/v1/users/me` - Get current user
- `PUT /api/v1/users/me` - Update profile

### Gyms (Coming Soon)
- `GET /api/v1/gyms` - List gyms
- `GET /api/v1/gyms/{id}` - Get gym details

### Bookings (Coming Soon)
- `POST /api/v1/bookings` - Create booking
- `GET /api/v1/bookings` - Get bookings

## Development

### Code Formatting

```bash
black app/
```

### Linting

```bash
flake8 app/
```

### Type Checking

```bash
mypy app/
```

### Running Tests

```bash
pytest
```

## Database Migrations

```bash
# Create migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

## Notes

- OTP is disabled by default (mock mode). Set `OTP_ENABLED=True` in `.env` to enable real SMS via Twilio.
- Payment is disabled by default (mock mode). Set `PAYMENT_ENABLED=True` to enable Razorpay.
- The database is SQLite by default. For production, use PostgreSQL.
