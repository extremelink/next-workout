"""
Review model
"""
import uuid
from datetime import datetime
from sqlalchemy import Column, String, Integer, Text, ForeignKey, DateTime, JSON
from sqlalchemy.orm import relationship
from app.db.base import Base


class Review(Base):
    """Review model for storing gym reviews"""

    __tablename__ = "reviews"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    gym_id = Column(String, ForeignKey("gyms.id", ondelete="CASCADE"), nullable=False, index=True)
    booking_id = Column(String, ForeignKey("bookings.id", ondelete="CASCADE"), nullable=False, unique=True)
    rating = Column(Integer, nullable=False)  # 1-5 stars
    comment = Column(Text, nullable=True)
    images = Column(JSON, nullable=True, default=[])  # Array of image URLs

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User", back_populates="reviews")
    gym = relationship("Gym", back_populates="reviews")
    booking = relationship("Booking", back_populates="review")

    def __repr__(self):
        return f"<Review {self.rating} stars - {self.gym_id}>"
