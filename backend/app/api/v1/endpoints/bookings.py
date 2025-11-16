"""
Booking API endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.base import get_db
from app.models import Booking, Gym, Slot, BookingStatusEnum, BookingTypeEnum
from app.schemas.booking import (
    BookingCreate, BookingUpdate, BookingResponse, BookingWithGymResponse
)
from app.api.dependencies import get_current_user
from app.models import User

router = APIRouter()


@router.post("/", response_model=BookingResponse)
def create_booking(
    booking_data: BookingCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Create a new booking (add to cart)

    - **gym_id**: ID of the gym
    - **slot_id**: ID of the time slot
    - **booking_type**: SelfTraining or PersonalTraining
    - **quantity**: Number of slots/hours
    """
    # Validate gym exists
    gym = db.query(Gym).filter(Gym.id == booking_data.gym_id).first()
    if not gym:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Gym not found"
        )

    # Validate slot exists and is available
    slot = db.query(Slot).filter(Slot.id == booking_data.slot_id).first()
    if not slot:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Slot not found"
        )

    if not slot.is_available or slot.available_slots < booking_data.quantity:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Slot not available or insufficient capacity"
        )

    # Calculate total amount
    if booking_data.booking_type == "SelfTraining":
        total_amount = slot.price_self_training * booking_data.quantity
    else:
        total_amount = slot.price_personal_training * booking_data.quantity

    # Create booking
    booking = Booking(
        user_id=current_user.id,
        gym_id=booking_data.gym_id,
        slot_id=booking_data.slot_id,
        booking_type=BookingTypeEnum[booking_data.booking_type.replace("Training", "_TRAINING").upper()],
        trainer_id=booking_data.trainer_id,
        date=slot.date,
        start_time=slot.start_time,
        end_time=slot.end_time,
        quantity=booking_data.quantity,
        total_amount=total_amount,
        status=BookingStatusEnum.PENDING
    )

    db.add(booking)
    db.commit()
    db.refresh(booking)

    return booking


@router.get("/cart", response_model=List[BookingWithGymResponse])
def get_cart(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get user's cart (pending bookings)
    """
    bookings = db.query(Booking).filter(
        Booking.user_id == current_user.id,
        Booking.status == BookingStatusEnum.PENDING
    ).all()

    # Add gym details to each booking
    result = []
    for booking in bookings:
        gym = db.query(Gym).filter(Gym.id == booking.gym_id).first()
        booking_dict = {
            "id": booking.id,
            "user_id": booking.user_id,
            "gym_id": booking.gym_id,
            "slot_id": booking.slot_id,
            "booking_type": booking.booking_type.value,
            "trainer_id": booking.trainer_id,
            "date": booking.date,
            "start_time": booking.start_time,
            "end_time": booking.end_time,
            "quantity": booking.quantity,
            "total_amount": booking.total_amount,
            "status": booking.status.value,
            "created_at": booking.created_at,
            "updated_at": booking.updated_at,
            "gym": {
                "id": gym.id,
                "name": gym.name,
                "address": gym.address,
                "city": gym.city,
                "images": gym.images
            } if gym else None
        }
        result.append(BookingWithGymResponse(**booking_dict))

    return result


@router.get("/history", response_model=List[BookingWithGymResponse])
def get_booking_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get user's booking history (confirmed, cancelled, completed)
    """
    bookings = db.query(Booking).filter(
        Booking.user_id == current_user.id,
        Booking.status != BookingStatusEnum.PENDING
    ).order_by(Booking.created_at.desc()).all()

    # Add gym details
    result = []
    for booking in bookings:
        gym = db.query(Gym).filter(Gym.id == booking.gym_id).first()
        booking_dict = {
            "id": booking.id,
            "user_id": booking.user_id,
            "gym_id": booking.gym_id,
            "slot_id": booking.slot_id,
            "booking_type": booking.booking_type.value,
            "trainer_id": booking.trainer_id,
            "date": booking.date,
            "start_time": booking.start_time,
            "end_time": booking.end_time,
            "quantity": booking.quantity,
            "total_amount": booking.total_amount,
            "status": booking.status.value,
            "created_at": booking.created_at,
            "updated_at": booking.updated_at,
            "gym": {
                "id": gym.id,
                "name": gym.name,
                "address": gym.address,
                "city": gym.city,
                "images": gym.images
            } if gym else None
        }
        result.append(BookingWithGymResponse(**booking_dict))

    return result


@router.put("/{booking_id}", response_model=BookingResponse)
def update_booking(
    booking_id: str,
    booking_data: BookingUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Update booking quantity
    """
    booking = db.query(Booking).filter(
        Booking.id == booking_id,
        Booking.user_id == current_user.id
    ).first()

    if not booking:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Booking not found"
        )

    # Only allow updates for pending bookings
    if booking.status != BookingStatusEnum.PENDING:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Can only update pending bookings"
        )

    # Update quantity and recalculate amount
    booking.quantity = booking_data.quantity
    slot = db.query(Slot).filter(Slot.id == booking.slot_id).first()

    if booking.booking_type == BookingTypeEnum.SELF_TRAINING:
        booking.total_amount = slot.price_self_training * booking_data.quantity
    else:
        booking.total_amount = slot.price_personal_training * booking_data.quantity

    db.commit()
    db.refresh(booking)

    return booking


@router.delete("/{booking_id}")
def delete_booking(
    booking_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Delete booking from cart
    """
    booking = db.query(Booking).filter(
        Booking.id == booking_id,
        Booking.user_id == current_user.id,
        Booking.status == BookingStatusEnum.PENDING
    ).first()

    if not booking:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Booking not found or already processed"
        )

    db.delete(booking)
    db.commit()

    return {"message": "Booking deleted successfully"}


@router.post("/checkout")
def checkout(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Checkout cart (confirm bookings and initiate payment)
    """
    # Get all pending bookings
    bookings = db.query(Booking).filter(
        Booking.user_id == current_user.id,
        Booking.status == BookingStatusEnum.PENDING
    ).all()

    if not bookings:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cart is empty"
        )

    # Calculate total amount
    total_amount = sum(booking.total_amount for booking in bookings)

    # In mock payment mode, just confirm bookings
    for booking in bookings:
        booking.status = BookingStatusEnum.CONFIRMED

        # Update slot availability
        slot = db.query(Slot).filter(Slot.id == booking.slot_id).first()
        if slot:
            slot.available_slots -= booking.quantity

    db.commit()

    return {
        "message": "Checkout successful",
        "booking_count": len(bookings),
        "total_amount": total_amount,
        "payment_method": "mock"  # In real app, integrate with payment gateway
    }
