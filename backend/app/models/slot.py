"""
Slot model
"""
import uuid
from datetime import datetime
from sqlalchemy import Column, String, Date, Time, Integer, Float, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base


class Slot(Base):
    """Slot model for storing gym time slots"""

    __tablename__ = "slots"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    gym_id = Column(String, ForeignKey("gyms.id", ondelete="CASCADE"), nullable=False, index=True)
    date = Column(Date, nullable=False, index=True)
    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)
    capacity = Column(Integer, default=20, nullable=False)  # Maximum people allowed
    available_slots = Column(Integer, default=20, nullable=False)  # Current available slots
    price_self_training = Column(Float, nullable=False)  # Price for self-training per hour
    price_personal_training = Column(Float, nullable=False)  # Price for personal training per hour
    is_available = Column(Boolean, default=True, nullable=False)

    # Relationships
    gym = relationship("Gym", back_populates="slots")
    bookings = relationship("Booking", back_populates="slot")

    def __repr__(self):
        return f"<Slot {self.date} {self.start_time}-{self.end_time}>"
