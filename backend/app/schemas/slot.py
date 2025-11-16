"""
Slot schemas for API request/response validation
"""
from pydantic import BaseModel
from datetime import date, time


class SlotResponse(BaseModel):
    """Schema for slot response"""
    id: str
    gym_id: str
    date: date
    start_time: time
    end_time: time
    capacity: int
    available_slots: int
    price_self_training: float
    price_personal_training: float
    is_available: bool

    class Config:
        from_attributes = True
