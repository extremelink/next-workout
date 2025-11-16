"""
Pydantic schemas for API validation
"""
from app.schemas.user import UserCreate, UserUpdate, UserResponse
from app.schemas.auth import (
    SendOTPRequest, SendOTPResponse,
    VerifyOTPRequest, TokenResponse, RefreshTokenRequest
)
from app.schemas.gym import (
    GymListItem, GymDetailResponse, GymListResponse,
    EquipmentResponse, AmenityResponse
)
from app.schemas.slot import SlotResponse
from app.schemas.booking import (
    BookingCreate, BookingUpdate, BookingResponse, BookingWithGymResponse
)

__all__ = [
    "UserCreate", "UserUpdate", "UserResponse",
    "SendOTPRequest", "SendOTPResponse",
    "VerifyOTPRequest", "TokenResponse", "RefreshTokenRequest",
    "GymListItem", "GymDetailResponse", "GymListResponse",
    "EquipmentResponse", "AmenityResponse",
    "SlotResponse",
    "BookingCreate", "BookingUpdate", "BookingResponse", "BookingWithGymResponse",
]
