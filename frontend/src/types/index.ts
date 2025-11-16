/**
 * TypeScript type definitions
 */

// User types
export interface User {
  id: string;
  phoneNumber: string;
  countryCode: string;
  name: string;
  email?: string;
  gender?: 'Male' | 'Female' | 'Other';
  dateOfBirth?: string;
  profilePhotoUrl?: string;
  createdAt: string;
  updatedAt: string;
}

// Gym types
export interface Gym {
  id: string;
  name: string;
  description: string;
  address: string;
  latitude: number;
  longitude: number;
  city: string;
  state: string;
  pincode: string;
  images: string[];
  rating: number;
  reviewCount: number;
  distance?: number; // In kilometers
  createdAt: string;
  updatedAt: string;
}

// Equipment types
export enum EquipmentCategory {
  Cardio = 'Cardio',
  Strength = 'Strength',
}

export interface Equipment {
  id: string;
  gymId: string;
  name: string;
  category: EquipmentCategory;
  quantity: number;
  isAvailable: boolean;
}

// Amenity types
export interface Amenity {
  id: string;
  gymId: string;
  name: string;
  isAvailable: boolean;
}

// Slot types
export interface Slot {
  id: string;
  gym_id: string;
  date: string;
  start_time: string;
  end_time: string;
  capacity: number;
  available_slots: number;
  price_self_training: number;
  price_personal_training: number;
  is_available: boolean;
}

// Booking types
export enum BookingType {
  SelfTraining = 'SelfTraining',
  PersonalTraining = 'PersonalTraining',
}

export enum BookingStatus {
  Pending = 'Pending',
  Confirmed = 'Confirmed',
  Cancelled = 'Cancelled',
  Completed = 'Completed',
}

export interface Booking {
  id: string;
  userId: string;
  gymId: string;
  slotId: string;
  bookingType: BookingType;
  trainerId?: string;
  date: string;
  startTime: string;
  endTime: string;
  quantity: number;
  totalAmount: number;
  status: BookingStatus;
  paymentId?: string;
  gym?: Gym;
  createdAt: string;
  updatedAt: string;
}

// Payment types
export enum PaymentMethod {
  UPI = 'UPI',
  Card = 'Card',
  Wallet = 'Wallet',
}

export enum PaymentStatus {
  Pending = 'Pending',
  Success = 'Success',
  Failed = 'Failed',
}

export interface Payment {
  id: string;
  bookingId: string;
  userId: string;
  amount: number;
  paymentMethod: PaymentMethod;
  paymentDetails: any;
  status: PaymentStatus;
  transactionId: string;
  createdAt: string;
  updatedAt: string;
}

// Review types
export interface Review {
  id: string;
  userId: string;
  gymId: string;
  bookingId: string;
  rating: number;
  comment: string;
  images?: string[];
  userName?: string;
  userPhoto?: string;
  createdAt: string;
}

// Location types
export interface Location {
  city: string;
  state: string;
  country: string;
  latitude?: number;
  longitude?: number;
}

// API Response types
export interface ApiResponse<T = any> {
  data?: T;
  message?: string;
  error?: string;
  statusCode: number;
}

// Navigation types
export type RootStackParamList = {
  Login: undefined;
  OTP: { phoneNumber: string; countryCode: string };
  Home: undefined;
  GymDetails: { gymId: string };
  Booking: { gymId: string; bookingType: BookingType };
  Cart: undefined;
  Payment: { bookingIds: string[] };
  BookingConfirmation: { bookingIds: string[] };
  Profile: undefined;
  Search: undefined;
  Favorites: undefined;
  BookingHistory: undefined;
};
