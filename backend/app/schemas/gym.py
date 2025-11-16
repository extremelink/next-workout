"""
Gym schemas for API request/response validation
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class EquipmentResponse(BaseModel):
    """Schema for equipment response"""
    id: str
    gym_id: str
    name: str
    category: str
    quantity: int
    is_available: bool

    class Config:
        from_attributes = True


class AmenityResponse(BaseModel):
    """Schema for amenity response"""
    id: str
    gym_id: str
    name: str
    is_available: bool

    class Config:
        from_attributes = True


class GymListItem(BaseModel):
    """Schema for gym list item (summary)"""
    id: str
    name: str
    address: str
    city: str
    latitude: float
    longitude: float
    images: List[str] = []
    rating: float
    review_count: int
    distance: Optional[float] = None  # Distance from user in km

    class Config:
        from_attributes = True


class GymDetailResponse(BaseModel):
    """Schema for detailed gym response"""
    id: str
    name: str
    description: Optional[str] = None
    address: str
    city: str
    state: str
    pincode: str
    latitude: float
    longitude: float
    images: List[str] = []
    rating: float
    review_count: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class GymListResponse(BaseModel):
    """Schema for gym list response with pagination"""
    total: int
    page: int
    page_size: int
    gyms: List[GymListItem]
