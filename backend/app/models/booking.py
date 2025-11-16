"""
Booking model
"""
import uuid
from datetime import datetime
from sqlalchemy import Column, String, Date, Time, Integer, Float, Enum, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.db.base import Base
import enum


class BookingTypeEnum(enum.Enum):
    """Booking type enumeration"""
    SELF_TRAINING = "SelfTraining"
    PERSONAL_TRAINING = "PersonalTraining"


class BookingStatusEnum(enum.Enum):
    """Booking status enumeration"""
    PENDING = "Pending"
    CONFIRMED = "Confirmed"
    CANCELLED = "Cancelled"
    COMPLETED = "Completed"


class Booking(Base):
    """Booking model for storing gym bookings"""

    __tablename__ = "bookings"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    gym_id = Column(String, ForeignKey("gyms.id", ondelete="CASCADE"), nullable=False, index=True)
    slot_id = Column(String, ForeignKey("slots.id", ondelete="CASCADE"), nullable=False, index=True)
    booking_type = Column(Enum(BookingTypeEnum), nullable=False)
    trainer_id = Column(String, nullable=True)  # For personal training
    date = Column(Date, nullable=False, index=True)
    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)
    quantity = Column(Integer, default=1, nullable=False)  # Number of slots/hours
    total_amount = Column(Float, nullable=False)
    status = Column(Enum(BookingStatusEnum), default=BookingStatusEnum.PENDING, nullable=False, index=True)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User", back_populates="bookings")
    gym = relationship("Gym", back_populates="bookings")
    slot = relationship("Slot", back_populates="bookings")
    payment = relationship("Payment", back_populates="booking", uselist=False, foreign_keys="[Payment.booking_id]")
    review = relationship("Review", back_populates="booking", uselist=False)

    def __repr__(self):
        return f"<Booking {self.id} - {self.status.value}>"
