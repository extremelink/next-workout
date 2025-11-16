"""
Payment model
"""
import uuid
from datetime import datetime
from sqlalchemy import Column, String, Float, Enum, ForeignKey, DateTime, JSON
from sqlalchemy.orm import relationship
from app.db.base import Base
import enum


class PaymentMethodEnum(enum.Enum):
    """Payment method enumeration"""
    UPI = "UPI"
    CARD = "Card"
    WALLET = "Wallet"


class PaymentStatusEnum(enum.Enum):
    """Payment status enumeration"""
    PENDING = "Pending"
    SUCCESS = "Success"
    FAILED = "Failed"


class Payment(Base):
    """Payment model for storing payment information"""

    __tablename__ = "payments"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    booking_id = Column(String, ForeignKey("bookings.id", ondelete="CASCADE"), nullable=True, index=True)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    amount = Column(Float, nullable=False)
    payment_method = Column(Enum(PaymentMethodEnum), nullable=False)
    payment_details = Column(JSON, nullable=True)  # Store payment gateway response
    status = Column(Enum(PaymentStatusEnum), default=PaymentStatusEnum.PENDING, nullable=False, index=True)
    transaction_id = Column(String, unique=True, nullable=True, index=True)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User", back_populates="payments")
    booking = relationship("Booking", back_populates="payment")

    def __repr__(self):
        return f"<Payment {self.transaction_id} - {self.status.value}>"
