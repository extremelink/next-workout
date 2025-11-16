"""
Booking schemas for API request/response validation
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import date, time, datetime


class BookingCreate(BaseModel):
    """Schema for creating a booking"""
    gym_id: str
    slot_id: str
    booking_type: str = Field(..., pattern="^(SelfTraining|PersonalTraining)$")
    trainer_id: Optional[str] = None
    quantity: int = Field(default=1, ge=1)


class BookingUpdate(BaseModel):
    """Schema for updating a booking (e.g., quantity)"""
    quantity: int = Field(..., ge=1)


class BookingResponse(BaseModel):
    """Schema for booking response"""
    id: str
    user_id: str
    gym_id: str
    slot_id: str
    booking_type: str
    trainer_id: Optional[str] = None
    date: date
    start_time: time
    end_time: time
    quantity: int
    total_amount: float
    status: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class BookingWithGymResponse(BookingResponse):
    """Schema for booking with gym details"""
    gym: Optional[dict] = None
