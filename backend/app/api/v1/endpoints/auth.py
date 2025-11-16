"""
Authentication API endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.base import get_db
from app.schemas.auth import (
    SendOTPRequest, SendOTPResponse,
    VerifyOTPRequest, TokenResponse
)
from app.services import auth_service
from app.core.config import settings

router = APIRouter()


@router.post("/send-otp", response_model=SendOTPResponse)
def send_otp(
    request: SendOTPRequest,
    db: Session = Depends(get_db)
):
    """
    Send OTP to user's phone number

    - **phone_number**: User's phone number
    - **country_code**: Country code (default: +91)
    """
    try:
        # Create or update OTP
        otp = auth_service.create_or_update_otp(
            db,
            request.phone_number,
            request.country_code
        )

        # Send OTP via SMS
        success = auth_service.send_otp_sms(
            f"{request.country_code}{request.phone_number}",
            otp.otp_code
        )

        if not success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to send OTP"
            )

        return SendOTPResponse(
            message="OTP sent successfully",
            phone_number=request.phone_number,
            expires_in_minutes=settings.OTP_EXPIRY_MINUTES
        )

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error sending OTP: {str(e)}"
        )


@router.post("/verify-otp", response_model=TokenResponse)
def verify_otp(
    request: VerifyOTPRequest,
    db: Session = Depends(get_db)
):
    """
    Verify OTP and login user

    - **phone_number**: User's phone number
    - **country_code**: Country code (default: +91)
    - **otp_code**: OTP code received via SMS
    """
    # Verify OTP
    otp = auth_service.verify_otp(db, request.phone_number, request.otp_code)

    if not otp:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid or expired OTP"
        )

    # Get or create user
    user = auth_service.get_or_create_user(
        db,
        request.phone_number,
        request.country_code
    )

    # Create access token
    tokens = auth_service.create_tokens_for_user(user)

    return TokenResponse(**tokens)


@router.post("/logout")
def logout():
    """
    Logout user (client should delete token)
    """
    return {"message": "Logged out successfully"}
