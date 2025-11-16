"""
User API endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.base import get_db
from app.models import User
from app.schemas.user import UserResponse, UserUpdate
from app.api.dependencies import get_current_user

router = APIRouter()


@router.get("/me", response_model=UserResponse)
def get_current_user_profile(
    current_user: User = Depends(get_current_user)
):
    """
    Get current user's profile
    """
    return current_user


@router.put("/me", response_model=UserResponse)
def update_user_profile(
    user_data: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Update current user's profile

    - **name**: User's name
    - **email**: User's email
    - **gender**: User's gender (Male/Female/Other)
    - **date_of_birth**: User's date of birth
    """
    # Update fields
    if user_data.name is not None:
        current_user.name = user_data.name
    if user_data.email is not None:
        current_user.email = user_data.email
    if user_data.gender is not None:
        from app.models.user import GenderEnum
        current_user.gender = GenderEnum[user_data.gender.upper()]
    if user_data.date_of_birth is not None:
        current_user.date_of_birth = user_data.date_of_birth

    db.commit()
    db.refresh(current_user)

    return current_user
