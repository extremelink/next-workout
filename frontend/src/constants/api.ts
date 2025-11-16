/**
 * API configuration and endpoints
 */

// Base URL for API (change this based on environment)
export const API_BASE_URL = __DEV__
  ? 'http://192.168.1.178:8001'  // Your computer's WiFi IP
  : 'https://api.nextworkout.com';

// API endpoints
export const API_ENDPOINTS = {
  // Auth
  SEND_OTP: '/api/v1/auth/send-otp',
  VERIFY_OTP: '/api/v1/auth/verify-otp',
  REFRESH_TOKEN: '/api/v1/auth/refresh-token',
  LOGOUT: '/api/v1/auth/logout',

  // Users
  GET_ME: '/api/v1/users/me',
  UPDATE_ME: '/api/v1/users/me',
  UPLOAD_PHOTO: '/api/v1/users/me/photo',

  // Gyms
  LIST_GYMS: '/api/v1/gyms',
  GET_GYM: (id: string) => `/api/v1/gyms/${id}`,
  GET_GYM_EQUIPMENT: (id: string) => `/api/v1/gyms/${id}/equipment`,
  GET_GYM_AMENITIES: (id: string) => `/api/v1/gyms/${id}/amenities`,
  GET_GYM_REVIEWS: (id: string) => `/api/v1/gyms/${id}/reviews`,
  GET_GYM_SLOTS: (id: string) => `/api/v1/gyms/${id}/slots`,
  FAVORITE_GYM: (id: string) => `/api/v1/gyms/${id}/favorite`,
  GET_FAVORITES: '/api/v1/gyms/favorites',

  // Bookings
  CREATE_BOOKING: '/api/v1/bookings',
  GET_CART: '/api/v1/bookings/cart',
  UPDATE_BOOKING: (id: string) => `/api/v1/bookings/${id}`,
  DELETE_BOOKING: (id: string) => `/api/v1/bookings/${id}`,
  CHECKOUT: '/api/v1/bookings/checkout',
  GET_HISTORY: '/api/v1/bookings/history',
  GET_BOOKING: (id: string) => `/api/v1/bookings/${id}`,
  CANCEL_BOOKING: (id: string) => `/api/v1/bookings/${id}/cancel`,

  // Payments
  INITIATE_PAYMENT: '/api/v1/payments/initiate',
  VERIFY_PAYMENT: '/api/v1/payments/verify',
  GET_PAYMENT: (id: string) => `/api/v1/payments/${id}`,

  // Search
  SEARCH_GYMS: '/api/v1/search/gyms',
  SEARCH_LOCATIONS: '/api/v1/search/locations',

  // Reviews
  CREATE_REVIEW: '/api/v1/reviews',
  GET_REVIEW: (id: string) => `/api/v1/reviews/${id}`,
};

// HTTP status codes
export const HTTP_STATUS = {
  OK: 200,
  CREATED: 201,
  NO_CONTENT: 204,
  BAD_REQUEST: 400,
  UNAUTHORIZED: 401,
  FORBIDDEN: 403,
  NOT_FOUND: 404,
  INTERNAL_SERVER_ERROR: 500,
};
