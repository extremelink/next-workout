# Next Workout

A mobile application that enables users to discover, browse, and book gym sessions on a pay-per-use, hourly basis.

## Project Overview

Next Workout connects fitness enthusiasts with local gyms, providing flexible access to fitness facilities without long-term commitments. Users can:

- Browse and search for gyms in their location
- View detailed gym information (equipment, amenities, reviews)
- Book gym sessions by the hour (self-training or personal training)
- Manage bookings and make payments
- Track booking history and manage profile

## Architecture

This is a full-stack mobile application with:

- **Backend:** Python FastAPI REST API
- **Frontend:** React Native (Expo) for iOS and Android
- **Database:** SQLite (development) / PostgreSQL (production)

## Project Structure

```
next-workout/
├── backend/              # FastAPI backend
│   ├── app/
│   │   ├── api/         # API endpoints
│   │   ├── core/        # Configuration
│   │   ├── db/          # Database
│   │   ├── models/      # SQLAlchemy models
│   │   ├── schemas/     # Pydantic schemas
│   │   ├── services/    # Business logic
│   │   └── main.py      # FastAPI app
│   ├── requirements.txt
│   └── README.md
│
├── frontend/            # React Native mobile app
│   ├── src/
│   │   ├── screens/    # Screen components
│   │   ├── components/ # UI components
│   │   ├── navigation/ # Navigation
│   │   ├── services/   # API services
│   │   ├── contexts/   # State management
│   │   └── types/      # TypeScript types
│   ├── package.json
│   └── README.md
│
├── PRD.md              # Product Requirements Document
└── README.md           # This file
```

## Quick Start

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Mac/Linux
# venv\Scripts\activate   # On Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. Run the server:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at:
- API: http://localhost:8000
- Docs: http://localhost:8000/docs

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start Expo development server:
```bash
npm start
```

4. Run on device/emulator:
```bash
npm run android  # Android
npm run ios      # iOS (Mac only)
npm run web      # Web browser
```

Or scan the QR code with Expo Go app on your phone.

## Features

### MVP Features (Phase 1)

- ✅ Phone + OTP authentication
- ✅ Location-based gym discovery
- ✅ Gym details with equipment and amenities
- ✅ Booking flow (self-training and personal training)
- ✅ Cart management
- ✅ Payment integration (UPI)
- ✅ User profile management

### Upcoming Features (Phase 2)

- Search and filters
- Favorites/wishlist
- Booking history
- Push notifications
- Reviews and ratings

### Future Features (Phase 3)

- Gym owner dashboard
- Admin panel
- Analytics
- Referral program
- Social features

## Development Status

- [x] Project setup
- [x] Backend structure
- [x] Frontend structure
- [ ] Database models
- [ ] API endpoints
- [ ] Authentication flow
- [ ] UI screens
- [ ] Testing
- [ ] Deployment

## Tech Stack

### Backend
- **Language:** Python 3.9+
- **Framework:** FastAPI
- **Database:** SQLite → PostgreSQL
- **ORM:** SQLAlchemy
- **Auth:** JWT
- **SMS:** Twilio
- **Payment:** Razorpay/UPI

### Frontend
- **Framework:** React Native
- **Language:** TypeScript
- **Build Tool:** Expo
- **Navigation:** React Navigation
- **HTTP Client:** Axios
- **Storage:** AsyncStorage
- **Maps:** React Native Maps

## API Documentation

Once the backend is running, visit:
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## Environment Variables

### Backend (.env)
```
DATABASE_URL=sqlite:///./next_workout.db
SECRET_KEY=your-secret-key
OTP_ENABLED=False
TWILIO_ACCOUNT_SID=your_sid
TWILIO_AUTH_TOKEN=your_token
PAYMENT_ENABLED=False
RAZORPAY_KEY_ID=your_key
```

### Frontend
API configuration is in `src/constants/api.ts`

## Testing

### Backend
```bash
cd backend
pytest
```

### Frontend
```bash
cd frontend
npm test
```

## Deployment

### Backend (Production)

1. Use PostgreSQL database
2. Set environment to production
3. Deploy to:
   - Railway
   - Render
   - AWS EC2
   - DigitalOcean

### Frontend (Production)

1. Build for App Stores:
```bash
expo build:android
expo build:ios
```

2. Submit to:
   - Google Play Store
   - Apple App Store

## Contributing

This is a private project. Contributions are managed by the project team.

## Documentation

- [PRD (Product Requirements Document)](./PRD.md)
- [Backend README](./backend/README.md)
- [Frontend README](./frontend/README.md)
- [Wireframes](~/Downloads/Next Workout Wireframe Download/)

## Team

- **Project Manager:** Adyaksh Sharma
- **Developer:** Claude (Senior Full-Stack Developer)

## License

Proprietary - All rights reserved

## Support

For questions or issues, please contact the project team.

---

**Next Workout** - Your flexible fitness solution 💪
