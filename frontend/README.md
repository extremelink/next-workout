# Next Workout - Mobile App

React Native mobile application for the Next Workout gym booking platform.

## Tech Stack

- **Framework:** React Native with Expo
- **Language:** TypeScript
- **Navigation:** React Navigation
- **State Management:** React Context API
- **HTTP Client:** Axios
- **Storage:** AsyncStorage
- **Maps:** React Native Maps

## Project Structure

```
frontend/
├── src/
│   ├── screens/           # Screen components
│   ├── components/        # Reusable UI components
│   ├── navigation/        # Navigation configuration
│   ├── services/          # API services
│   ├── contexts/          # React Context providers
│   ├── utils/             # Utility functions
│   ├── types/             # TypeScript type definitions
│   ├── constants/         # App constants (colors, API, etc.)
│   └── assets/            # Images, icons, fonts
├── App.tsx                # Root component
├── app.json               # Expo configuration
├── package.json           # Dependencies
└── tsconfig.json          # TypeScript configuration
```

## Setup Instructions

### Prerequisites

- Node.js (v16 or higher)
- npm or yarn
- Expo CLI (optional, but recommended)
- iOS Simulator (for Mac) or Android Emulator

### 1. Install Dependencies

```bash
cd frontend
npm install
```

### 2. Start Development Server

```bash
# Start Expo development server
npm start

# Or run on specific platform
npm run android    # Android emulator
npm run ios        # iOS simulator (Mac only)
npm run web        # Web browser
```

### 3. Running on Physical Device

1. Install the **Expo Go** app on your iOS or Android device
2. Scan the QR code shown in the terminal after running `npm start`
3. The app will open in Expo Go

## Key Features

### Screens

1. **Authentication**
   - Login (Phone number)
   - OTP Verification

2. **Home**
   - Location selector
   - Gym listing with search
   - Favorites

3. **Gym Details**
   - Gym information
   - Equipment (Cardio/Strength)
   - Amenities
   - Reviews
   - Book a slot

4. **Booking**
   - Select training type (Self/Personal)
   - Choose date and time
   - Add to cart

5. **Cart**
   - View booked slots
   - Adjust quantity
   - Proceed to payment

6. **Payment**
   - UPI payment
   - Payment confirmation

7. **Profile**
   - View/edit profile
   - Booking history
   - Settings

### Components

- **GymCard** - Display gym information in a card
- **EquipmentList** - List of gym equipment
- **AmenityList** - List of amenities
- **BookingCard** - Display booking information
- **Button** - Reusable button component
- **Input** - Reusable input component
- **Header** - Screen header with navigation

## Environment Configuration

The API base URL is configured in `src/constants/api.ts`:

- **Development:** http://localhost:8000
- **Production:** https://api.nextworkout.com

To change the backend URL, modify the `API_BASE_URL` constant.

## API Integration

The app communicates with the FastAPI backend via REST API. All API calls are made through the `apiService` in `src/services/api.ts`.

### Authentication

JWT tokens are stored in AsyncStorage and automatically attached to API requests via axios interceptors.

### Error Handling

- Network errors are handled gracefully
- 401 errors trigger token refresh
- User-friendly error messages

## Styling

The app uses inline styles with StyleSheet for components. Colors are defined in `src/constants/colors.ts`:

- **Primary Color:** #FF9500 (Orange)
- **Background:** #FFFFFF (White)
- **Text:** #000000 (Black)
- **Gray:** #8E8E93

## Navigation

The app uses React Navigation with a stack navigator:

```
Auth Stack (Not logged in)
├── Login
└── OTP

Main Stack (Logged in)
├── Home
├── GymDetails
├── Booking
├── Cart
├── Payment
├── BookingConfirmation
└── Profile
```

## State Management

- **Auth State:** Managed by `AuthContext` (src/contexts/AuthContext.tsx)
- **Local State:** Using React hooks (useState, useEffect)
- **Global State:** Context API (can be extended with Redux if needed)

## Testing

```bash
# Run tests
npm test

# Run tests with coverage
npm test -- --coverage
```

## Building for Production

### Android

```bash
# Build APK
expo build:android

# Build App Bundle (AAB)
expo build:android -t app-bundle
```

### iOS

```bash
# Build IPA
expo build:ios
```

## Troubleshooting

### Metro bundler issues

```bash
# Clear cache
npm start -- --clear

# Or
expo start -c
```

### Network requests failing

- Ensure backend server is running at http://localhost:8000
- For Android emulator, use http://10.0.2.2:8000
- For iOS simulator, use http://localhost:8000
- Check CORS settings in backend

### Module not found

```bash
# Reinstall dependencies
rm -rf node_modules package-lock.json
npm install
```

## Resources

- [React Native Documentation](https://reactnative.dev/)
- [Expo Documentation](https://docs.expo.dev/)
- [React Navigation](https://reactnavigation.org/)
- [Next Workout PRD](../PRD.md)

## License

Proprietary - All rights reserved
