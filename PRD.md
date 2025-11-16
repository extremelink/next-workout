# Product Requirements Document (PRD)
## Next Workout - Gym Booking Mobile Application

**Version:** 1.0
**Last Updated:** November 15, 2024
**Project Manager:** Adyaksh Sharma
**Developer:** Claude (Senior Full-Stack Developer)

---

## 1. Executive Summary

**Product Name:** Next Workout
**Product Type:** Mobile Application (iOS & Android)
**Category:** Health & Fitness / Marketplace

### 1.1 Product Vision
Next Workout is a mobile application that enables users to discover, browse, and book gym sessions on a pay-per-use, hourly basis. The app connects fitness enthusiasts with local gyms, providing flexible access to fitness facilities without long-term commitments.

### 1.2 Target Audience
- Fitness enthusiasts seeking flexible gym access
- Travelers needing temporary gym access
- People who want to try different gyms before committing
- Users who prefer pay-per-use over monthly memberships

### 1.3 Key Value Propositions
- **Flexibility:** Book gym sessions by the hour
- **Discovery:** Find and compare gyms in your area
- **Transparency:** View equipment, amenities, and reviews before booking
- **Convenience:** Simple booking and payment process

---

## 2. Technical Stack

### 2.1 Backend
- **Framework:** Python FastAPI
- **Database:** SQLite (development) → PostgreSQL (production)
- **Authentication:** Phone + OTP verification
- **API Style:** RESTful API

### 2.2 Frontend
- **Framework:** React Native
- **Platforms:** iOS and Android
- **Navigation:** React Navigation
- **State Management:** React Context API / Redux (TBD)

### 2.3 Third-Party Services
- **SMS Service:** Twilio (for OTP)
- **Payment Gateway:** UPI/Razorpay
- **Maps Integration:** Google Maps API
- **Image Storage:** AWS S3 / Cloudinary

---

## 3. User Roles & Permissions

### 3.1 End User (Primary)
- Browse gyms
- Search and filter gyms by location
- View gym details (equipment, amenities, reviews)
- Book gym slots
- Manage bookings in cart
- Make payments
- View booking history
- Manage profile

### 3.2 Gym Owner (Future Phase)
- Register gym
- Manage gym details
- Set pricing and availability
- View bookings and revenue

### 3.3 Admin (Future Phase)
- Manage users and gyms
- View analytics
- Handle disputes

---

## 4. Feature Requirements

### 4.1 Authentication & User Management

#### 4.1.1 Phone Number Login
**Priority:** P0 (Must Have)

**User Flow:**
1. User opens app
2. Enters phone number with country code (+91)
3. Receives OTP via SMS
4. Enters OTP for verification
5. Gains access to the app

**Technical Requirements:**
- Phone number validation
- OTP generation (6-digit)
- OTP expiry (5 minutes)
- Rate limiting (prevent spam)
- Session management with JWT tokens

**UI Screens:**
- Login Screen (LOGIN IN.png)
- OTP Verification Screen (OTP.png)

#### 4.1.2 User Profile
**Priority:** P0 (Must Have)

**Fields:**
- Profile photo (optional)
- Full name
- Gender (dropdown)
- Date of birth (date picker)
- Phone number (read-only, from login)
- Email address

**Technical Requirements:**
- Image upload for profile photo
- Form validation
- Update profile API endpoint

**UI Screen:**
- User Profile (User Profile.png)

---

### 4.2 Location & Discovery

#### 4.2.1 Location Selection
**Priority:** P0 (Must Have)

**Features:**
- Display current location (e.g., "Indranagar, Bengaluru")
- Allow location change via dropdown/search
- Search location by typing
- Select location from map view

**Technical Requirements:**
- Geolocation API integration
- Location autocomplete
- Store user's preferred location

**UI Screens:**
- Location selector on Home Screen
- Search Location Screen (Search Location.png)
- Type Location Screen (Type Location.png)

#### 4.2.2 Gym Listing (Home Screen)
**Priority:** P0 (Must Have)

**Features:**
- Display list of gyms in selected location
- Show for each gym:
  - Gym image
  - Gym name
  - Address and distance from user
  - Rating (star rating + review count)
  - "View in Maps" link
  - Favorite/heart icon
- Search bar with text and voice search
- Pull to refresh

**Technical Requirements:**
- Pagination/infinite scroll
- Distance calculation from user location
- Search functionality
- Favorite/unfavorite API

**UI Screen:**
- Home Screen (Home Screen.png)

---

### 4.3 Gym Details

#### 4.3.1 Gym Overview
**Priority:** P0 (Must Have)

**Features:**
- Image carousel (swipeable)
- Gym name, address, rating
- Share button
- Favorite button
- "View in Maps" link
- Equipment section:
  - Tabs for Cardio and Strength
  - List of available equipment
  - "View all equipments" expandable section
- Amenities section:
  - List of amenities (AC, Parking, Locker Room, etc.)
  - "View all amenities" expandable section
- Transformations section:
  - Before/after image slider
  - Timeline (Jan 2025 - Aug 2025)
- Testimonials section:
  - User reviews and feedback
- "Book a Slot" button (sticky at bottom)

**Technical Requirements:**
- Image carousel component
- Tab navigation for equipment types
- Expandable/collapsible sections
- Smooth scrolling
- Deep linking for sharing

**UI Screens:**
- Overview - Strength (Overview - Strength.png)
- Overview - Cardio (Overview - Cardio.png)

---

### 4.4 Booking Flow

#### 4.4.1 Training Type Selection
**Priority:** P0 (Must Have)

**Options:**
- Self Training (use gym equipment independently)
- Personal Training (with a trainer)

**For Self Training:**
- Select date and time slot
- Select duration (hourly)
- View pricing

**For Personal Training:**
- Select trainer
- Select date and time slot
- Select duration
- View pricing (higher than self-training)

**UI Screens:**
- Self Training selection screens (Self Training - 1.png to Self Training - 4.png)
- Personal Training selection screens (Personal Training - 1.png to Personal Training - 6.png)
- Select screen (Select.png)

#### 4.4.2 Cart Management
**Priority:** P0 (Must Have)

**Features:**
- Display booked slots with details:
  - Training type (Self/Personal)
  - Date and time
  - Gym name and location
- Quantity adjustment (+/- buttons)
- Bill details:
  - Slot price
  - Total amount
- Gym direction link ("View in Maps")
- Terms of Service
- Cancellation Policy link
- Gym Policy link
- Payment method selector
- "Pay" button

**Technical Requirements:**
- Cart state management
- Quantity update API
- Price calculation
- Remove item from cart

**UI Screens:**
- Cart - 1 (Cart - 1.png)
- Cart - 2 (Cart - 2.png)

#### 4.4.3 Payment
**Priority:** P0 (Must Have)

**Features:**
- Payment method selection (UPI)
- Enter UPI ID
- Verify payment
- Booking confirmation

**Technical Requirements:**
- Payment gateway integration (Razorpay/UPI)
- Payment status verification
- Transaction record
- Send confirmation SMS/email

**UI Screens:**
- UPI Checkout - 1 (UPI Checkout - 1.png)
- UPI Checkout - 2 (UPI Checkout - 2.png)
- Booking Confirmation (Booking Confirmation - 1.png)

---

### 4.5 Search & Filter

#### 4.5.1 Search
**Priority:** P1 (Should Have)

**Features:**
- Text search for gym names
- Voice search
- Search by equipment type
- Search by amenities
- Recent searches

**Technical Requirements:**
- Full-text search API
- Search autocomplete
- Voice recognition API

#### 4.5.2 Filters
**Priority:** P1 (Should Have)

**Filter Options:**
- Distance (1km, 2km, 5km, 10km)
- Rating (4+, 3+, etc.)
- Price range
- Amenities (AC, Parking, Sauna, etc.)
- Equipment type (Cardio, Strength)
- Availability (time slots)

---

### 4.6 Additional Features (Future Phases)

#### 4.6.1 Favorites/Wishlist
**Priority:** P1 (Should Have)
- Save favorite gyms
- Quick access to favorites

#### 4.6.2 Booking History
**Priority:** P1 (Should Have)
- View past bookings
- View upcoming bookings
- Cancel bookings (with policy)

#### 4.6.3 Notifications
**Priority:** P1 (Should Have)
- Booking confirmation
- Reminder before session
- Payment confirmation
- Promotional offers

#### 4.6.4 Reviews & Ratings
**Priority:** P2 (Nice to Have)
- Rate gym after session
- Write review
- Upload photos

---

## 5. Data Models

### 5.1 Core Entities

#### User
```
- id (UUID)
- phone_number (string, unique)
- country_code (string)
- name (string)
- email (string, optional)
- gender (enum: Male, Female, Other)
- date_of_birth (date)
- profile_photo_url (string, optional)
- created_at (timestamp)
- updated_at (timestamp)
```

#### Gym
```
- id (UUID)
- name (string)
- description (text)
- address (string)
- latitude (float)
- longitude (float)
- city (string)
- state (string)
- pincode (string)
- images (array of strings)
- rating (float)
- review_count (integer)
- created_at (timestamp)
- updated_at (timestamp)
```

#### Equipment
```
- id (UUID)
- gym_id (UUID, foreign key)
- name (string)
- category (enum: Cardio, Strength)
- quantity (integer)
- is_available (boolean)
```

#### Amenity
```
- id (UUID)
- gym_id (UUID, foreign key)
- name (string)
- is_available (boolean)
```

#### Slot
```
- id (UUID)
- gym_id (UUID, foreign key)
- date (date)
- start_time (time)
- end_time (time)
- capacity (integer)
- available_slots (integer)
- price_self_training (decimal)
- price_personal_training (decimal)
- is_available (boolean)
```

#### Booking
```
- id (UUID)
- user_id (UUID, foreign key)
- gym_id (UUID, foreign key)
- slot_id (UUID, foreign key)
- booking_type (enum: SelfTraining, PersonalTraining)
- trainer_id (UUID, optional)
- date (date)
- start_time (time)
- end_time (time)
- quantity (integer)
- total_amount (decimal)
- status (enum: Pending, Confirmed, Cancelled, Completed)
- payment_id (UUID, foreign key)
- created_at (timestamp)
- updated_at (timestamp)
```

#### Payment
```
- id (UUID)
- booking_id (UUID, foreign key)
- user_id (UUID, foreign key)
- amount (decimal)
- payment_method (enum: UPI, Card, Wallet)
- payment_details (JSON)
- status (enum: Pending, Success, Failed)
- transaction_id (string)
- created_at (timestamp)
- updated_at (timestamp)
```

#### Review
```
- id (UUID)
- user_id (UUID, foreign key)
- gym_id (UUID, foreign key)
- booking_id (UUID, foreign key)
- rating (integer, 1-5)
- comment (text)
- images (array of strings, optional)
- created_at (timestamp)
```

#### Favorite
```
- id (UUID)
- user_id (UUID, foreign key)
- gym_id (UUID, foreign key)
- created_at (timestamp)
```

---

## 6. API Endpoints

### 6.1 Authentication
- `POST /api/auth/send-otp` - Send OTP to phone number
- `POST /api/auth/verify-otp` - Verify OTP and login
- `POST /api/auth/refresh-token` - Refresh JWT token
- `POST /api/auth/logout` - Logout user

### 6.2 User
- `GET /api/users/me` - Get current user profile
- `PUT /api/users/me` - Update user profile
- `POST /api/users/me/photo` - Upload profile photo

### 6.3 Gyms
- `GET /api/gyms` - List gyms (with filters: location, distance, rating, etc.)
- `GET /api/gyms/{gym_id}` - Get gym details
- `GET /api/gyms/{gym_id}/equipment` - Get gym equipment
- `GET /api/gyms/{gym_id}/amenities` - Get gym amenities
- `GET /api/gyms/{gym_id}/reviews` - Get gym reviews
- `GET /api/gyms/{gym_id}/slots` - Get available slots
- `POST /api/gyms/{gym_id}/favorite` - Add gym to favorites
- `DELETE /api/gyms/{gym_id}/favorite` - Remove from favorites
- `GET /api/gyms/favorites` - Get user's favorite gyms

### 6.4 Bookings
- `POST /api/bookings` - Create a booking (add to cart)
- `GET /api/bookings/cart` - Get cart items
- `PUT /api/bookings/{booking_id}` - Update booking (quantity, etc.)
- `DELETE /api/bookings/{booking_id}` - Remove from cart
- `POST /api/bookings/checkout` - Checkout and initiate payment
- `GET /api/bookings/history` - Get booking history
- `GET /api/bookings/{booking_id}` - Get booking details
- `POST /api/bookings/{booking_id}/cancel` - Cancel booking

### 6.5 Payments
- `POST /api/payments/initiate` - Initiate payment
- `POST /api/payments/verify` - Verify payment status
- `GET /api/payments/{payment_id}` - Get payment details

### 6.6 Search
- `GET /api/search/gyms` - Search gyms by name, equipment, amenities
- `GET /api/search/locations` - Autocomplete locations

### 6.7 Reviews
- `POST /api/reviews` - Add review for a gym
- `GET /api/reviews/{review_id}` - Get review details

---

## 7. UI/UX Requirements

### 7.1 Design System
- **Primary Color:** Orange (#FF9500)
- **Secondary Color:** Black (#000000)
- **Background:** White (#FFFFFF) and Light Gray (#F5F5F5)
- **Typography:** Clean, modern sans-serif font
- **Button Style:** Rounded corners, orange fill for primary actions
- **Input Style:** Orange border, rounded corners

### 7.2 Navigation
- **Bottom Tab Navigation:** (Future)
  - Home
  - Search
  - Bookings
  - Profile
- **Stack Navigation:** For detailed views

### 7.3 Interactions
- Smooth transitions between screens
- Pull-to-refresh on list screens
- Loading indicators for async operations
- Error handling with user-friendly messages
- Success feedback (toast/snackbar)

---

## 8. Non-Functional Requirements

### 8.1 Performance
- API response time < 500ms (95th percentile)
- App launch time < 2 seconds
- Smooth 60fps animations
- Image loading with progressive enhancement

### 8.2 Security
- HTTPS for all API calls
- JWT token authentication
- Secure storage for tokens (Keychain/Keystore)
- Input validation and sanitization
- Rate limiting on APIs
- PCI compliance for payment data

### 8.3 Scalability
- Support 10,000+ concurrent users
- Database indexing for fast queries
- CDN for image delivery
- Caching strategy (Redis in future)

### 8.4 Reliability
- 99.9% uptime SLA
- Graceful error handling
- Offline mode (view cached data)
- Retry mechanism for failed requests

### 8.5 Accessibility
- Screen reader support
- Proper contrast ratios
- Keyboard navigation
- Text scaling support

---

## 9. Development Phases

### Phase 1: MVP (Weeks 1-4)
**Goal:** Core booking flow working end-to-end

**Deliverables:**
- Backend API with authentication, gyms, and bookings
- Mobile app with:
  - Login/OTP
  - Home screen with gym listing
  - Gym details screen
  - Booking flow
  - Cart and payment (mock)
  - User profile

### Phase 2: Enhancement (Weeks 5-6)
**Goal:** Polish and additional features

**Deliverables:**
- Real payment integration
- Search and filters
- Favorites
- Booking history
- Push notifications

### Phase 3: Launch Preparation (Weeks 7-8)
**Goal:** Production ready

**Deliverables:**
- Testing (unit, integration, E2E)
- Performance optimization
- Security audit
- App store submission
- Marketing materials

---

## 10. Success Metrics

### 10.1 User Metrics
- Number of registered users
- Daily Active Users (DAU)
- Monthly Active Users (MAU)
- User retention rate (Day 7, Day 30)

### 10.2 Business Metrics
- Number of bookings
- Booking conversion rate (views → bookings)
- Average booking value
- Revenue per user
- Churn rate

### 10.3 Technical Metrics
- API response time
- App crash rate
- Payment success rate
- Server uptime

---

## 11. Risks & Mitigation

### 11.1 Technical Risks
- **Risk:** Payment integration complexity
  - **Mitigation:** Start with mock payments, integrate real gateway in Phase 2
- **Risk:** SMS delivery failures
  - **Mitigation:** Use reliable SMS provider (Twilio), implement retry logic

### 11.2 Business Risks
- **Risk:** Low gym inventory
  - **Mitigation:** Partner with gyms early, seed database with popular gyms
- **Risk:** User adoption
  - **Mitigation:** Focus on UX, referral program, marketing campaign

---

## 12. Dependencies

### 12.1 External Dependencies
- Twilio (SMS OTP)
- Google Maps API (location, maps)
- Razorpay/UPI (payments)
- AWS S3/Cloudinary (image storage)

### 12.2 Internal Dependencies
- Design assets (icons, images)
- Gym data (seeding)
- Legal documentation (Terms of Service, Privacy Policy)

---

## 13. Open Questions

1. Should we allow users to book multiple gyms at the same time?
2. What is the cancellation policy? (e.g., 24 hours before session)
3. How do we handle no-shows?
4. Should we implement a rating system for users (not just gyms)?
5. Do we need a referral/rewards program?
6. Should trainers have profiles and ratings?

---

## 14. Appendix

### 14.1 Screen Flow Diagram
```
Login → OTP → Home → Gym Details → Booking → Cart → Payment → Confirmation
                ↓                                           ↓
             Profile ←───────────────────────────────────┘
```

### 14.2 Wireframe Reference
All wireframes are located in:
`~/Downloads/Next Workout Wireframe Download/`

**Key Screens:**
- Login: LOGIN IN.png
- OTP: OTP.png
- Home: Home Screen.png
- Gym Details: Overview - Strength.png, Overview - Cardio.png
- Booking: Self Training - [1-4].png, Personal Training - [1-6].png
- Cart: Cart - 1.png, Cart - 2.png
- Payment: UPI Checkout - 1.png, UPI Checkout - 2.png
- Confirmation: Booking Confirmation - 1.png
- Profile: User Profile.png

---

**Document Status:** Draft v1.0
**Next Review:** After feedback from stakeholders
