"""
OTP model for phone verification
"""
import uuid
from datetime import datetime, timedelta
from sqlalchemy import Column, String, DateTime, Boolean
from app.db.base import Base
from app.core.config import settings


class OTP(Base):
    """OTP model for storing one-time passwords"""

    __tablename__ = "otps"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    phone_number = Column(String, nullable=False, index=True)
    country_code = Column(String, nullable=False, default="+91")
    otp_code = Column(String, nullable=False)
    is_verified = Column(Boolean, default=False, nullable=False)
    expires_at = Column(DateTime, nullable=False)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        if not self.expires_at:
            self.expires_at = datetime.utcnow() + timedelta(
                minutes=settings.OTP_EXPIRY_MINUTES
            )

    @property
    def is_expired(self) -> bool:
        """Check if OTP is expired"""
        return datetime.utcnow() > self.expires_at

    def __repr__(self):
        return f"<OTP {self.phone_number} - {'Verified' if self.is_verified else 'Pending'}>"
