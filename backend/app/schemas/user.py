"""
User schemas for API request/response validation
"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    """Base user schema"""
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    gender: Optional[str] = None
    date_of_birth: Optional[datetime] = None


class UserCreate(BaseModel):
    """Schema for creating a new user"""
    phone_number: str = Field(..., min_length=10, max_length=15)
    country_code: str = Field(default="+91")
    name: Optional[str] = None


class UserUpdate(UserBase):
    """Schema for updating user profile"""
    pass


class UserResponse(UserBase):
    """Schema for user response"""
    id: str
    phone_number: str
    country_code: str
    profile_photo_url: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
