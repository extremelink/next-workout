"""
Gym API endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional
from app.db.base import get_db
from app.models import Gym, Equipment, Amenity, Slot
from app.schemas.gym import (
    GymListResponse, GymListItem, GymDetailResponse,
    EquipmentResponse, AmenityResponse
)
from app.schemas.slot import SlotResponse
from datetime import date

router = APIRouter()


def calculate_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Calculate distance between two coordinates using Haversine formula
    Returns distance in kilometers
    """
    from math import radians, cos, sin, asin, sqrt

    # Convert to radians
    lon1, lat1, lon2, lat2 = map(radians, [lon1, lat1, lon2, lat2])

    # Haversine formula
    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    c = 2 * asin(sqrt(a))

    # Radius of earth in kilometers
    r = 6371

    return round(c * r, 2)


@router.get("/", response_model=GymListResponse)
def list_gyms(
    city: Optional[str] = Query(None, description="Filter by city"),
    latitude: Optional[float] = Query(None, description="User latitude for distance calculation"),
    longitude: Optional[float] = Query(None, description="User longitude for distance calculation"),
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(10, ge=1, le=100, description="Items per page"),
    db: Session = Depends(get_db)
):
    """
    Get list of gyms

    - **city**: Filter by city name
    - **latitude, longitude**: User's location for distance calculation
    - **page**: Page number (default: 1)
    - **page_size**: Items per page (default: 10, max: 100)
    """
    query = db.query(Gym)

    # Filter by city if provided
    if city:
        query = query.filter(Gym.city.ilike(f"%{city}%"))

    # Get total count
    total = query.count()

    # Pagination
    skip = (page - 1) * page_size
    gyms = query.offset(skip).limit(page_size).all()

    # Convert to response format and calculate distance
    gym_items = []
    for gym in gyms:
        gym_dict = {
            "id": gym.id,
            "name": gym.name,
            "address": gym.address,
            "city": gym.city,
            "latitude": gym.latitude,
            "longitude": gym.longitude,
            "images": gym.images or [],
            "rating": gym.rating,
            "review_count": gym.review_count,
            "distance": None
        }

        # Calculate distance if user location provided
        if latitude and longitude:
            gym_dict["distance"] = calculate_distance(
                latitude, longitude,
                gym.latitude, gym.longitude
            )

        gym_items.append(GymListItem(**gym_dict))

    # Sort by distance if available
    if latitude and longitude:
        gym_items.sort(key=lambda x: x.distance if x.distance else float('inf'))

    return GymListResponse(
        total=total,
        page=page,
        page_size=page_size,
        gyms=gym_items
    )


@router.get("/{gym_id}", response_model=GymDetailResponse)
def get_gym_details(
    gym_id: str,
    db: Session = Depends(get_db)
):
    """
    Get detailed gym information

    - **gym_id**: Gym ID
    """
    gym = db.query(Gym).filter(Gym.id == gym_id).first()

    if not gym:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Gym not found"
        )

    return gym


@router.get("/{gym_id}/equipment", response_model=List[EquipmentResponse])
def get_gym_equipment(
    gym_id: str,
    category: Optional[str] = Query(None, description="Filter by category (Cardio/Strength)"),
    db: Session = Depends(get_db)
):
    """
    Get gym equipment

    - **gym_id**: Gym ID
    - **category**: Filter by category (Cardio or Strength)
    """
    # Check if gym exists
    gym = db.query(Gym).filter(Gym.id == gym_id).first()
    if not gym:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Gym not found"
        )

    query = db.query(Equipment).filter(Equipment.gym_id == gym_id)

    if category:
        query = query.filter(Equipment.category == category)

    equipment = query.all()
    return equipment


@router.get("/{gym_id}/amenities", response_model=List[AmenityResponse])
def get_gym_amenities(
    gym_id: str,
    db: Session = Depends(get_db)
):
    """
    Get gym amenities

    - **gym_id**: Gym ID
    """
    # Check if gym exists
    gym = db.query(Gym).filter(Gym.id == gym_id).first()
    if not gym:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Gym not found"
        )

    amenities = db.query(Amenity).filter(Amenity.gym_id == gym_id).all()
    return amenities


@router.get("/{gym_id}/slots", response_model=List[SlotResponse])
def get_gym_slots(
    gym_id: str,
    slot_date: Optional[date] = Query(None, description="Filter by date (YYYY-MM-DD)"),
    db: Session = Depends(get_db)
):
    """
    Get available time slots for a gym

    - **gym_id**: Gym ID
    - **slot_date**: Filter by specific date
    """
    # Check if gym exists
    gym = db.query(Gym).filter(Gym.id == gym_id).first()
    if not gym:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Gym not found"
        )

    query = db.query(Slot).filter(
        Slot.gym_id == gym_id,
        Slot.is_available == True
    )

    if slot_date:
        query = query.filter(Slot.date == slot_date)
    else:
        # Default to today and future dates
        query = query.filter(Slot.date >= date.today())

    slots = query.order_by(Slot.date, Slot.start_time).all()
    return slots
