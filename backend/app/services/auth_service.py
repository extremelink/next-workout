"""
Authentication service for OTP and user management
"""
import random
import string
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.models import User, OTP
from app.core.config import settings
from app.core.security import create_access_token


def generate_otp() -> str:
    """Generate a random OTP code"""
    if settings.OTP_ENABLED:
        # Generate random OTP
        return ''.join(random.choices(string.digits, k=settings.OTP_LENGTH))
    else:
        # Mock OTP for development
        return "123456"


def send_otp_sms(phone_number: str, otp_code: str) -> bool:
    """
    Send OTP via SMS using Twilio
    In mock mode, just print the OTP
    """
    if settings.OTP_ENABLED:
        try:
            from twilio.rest import Client
            client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
            message = client.messages.create(
                body=f"Your Next Workout OTP is: {otp_code}. Valid for {settings.OTP_EXPIRY_MINUTES} minutes.",
                from_=settings.TWILIO_PHONE_NUMBER,
                to=phone_number
            )
            return message.sid is not None
        except Exception as e:
            print(f"Error sending SMS: {e}")
            return False
    else:
        # Mock mode - just print OTP
        print(f"\n📱 Mock OTP for {phone_number}: {otp_code}\n")
        return True


def create_or_update_otp(db: Session, phone_number: str, country_code: str) -> OTP:
    """Create or update OTP for a phone number"""
    # Delete expired OTPs for this phone number
    db.query(OTP).filter(
        OTP.phone_number == phone_number,
        OTP.expires_at < datetime.utcnow()
    ).delete()

    # Check if there's a recent valid OTP
    existing_otp = db.query(OTP).filter(
        OTP.phone_number == phone_number,
        OTP.is_verified == False,
        OTP.expires_at > datetime.utcnow()
    ).first()

    if existing_otp:
        # Update existing OTP
        existing_otp.otp_code = generate_otp()
        existing_otp.expires_at = datetime.utcnow() + timedelta(minutes=settings.OTP_EXPIRY_MINUTES)
        existing_otp.created_at = datetime.utcnow()
        otp = existing_otp
    else:
        # Create new OTP
        otp = OTP(
            phone_number=phone_number,
            country_code=country_code,
            otp_code=generate_otp(),
            is_verified=False
        )
        db.add(otp)

    db.commit()
    db.refresh(otp)
    return otp


def verify_otp(db: Session, phone_number: str, otp_code: str) -> OTP:
    """Verify OTP code"""
    otp = db.query(OTP).filter(
        OTP.phone_number == phone_number,
        OTP.otp_code == otp_code,
        OTP.is_verified == False,
        OTP.expires_at > datetime.utcnow()
    ).first()

    if not otp:
        return None

    # Mark as verified
    otp.is_verified = True
    db.commit()
    return otp


def get_or_create_user(db: Session, phone_number: str, country_code: str) -> User:
    """Get existing user or create new one"""
    user = db.query(User).filter(User.phone_number == phone_number).first()

    if not user:
        user = User(
            phone_number=phone_number,
            country_code=country_code
        )
        db.add(user)
        db.commit()
        db.refresh(user)

    return user


def create_tokens_for_user(user: User) -> dict:
    """Create access token for user"""
    access_token = create_access_token(
        data={"sub": user.id, "phone": user.phone_number}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "phone_number": user.phone_number,
            "country_code": user.country_code,
            "name": user.name,
            "email": user.email,
            "profile_photo_url": user.profile_photo_url,
        }
    }
