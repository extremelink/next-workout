"""
Gym model
"""
import uuid
from datetime import datetime
from sqlalchemy import Column, String, Text, Float, Integer, DateTime, JSON
from sqlalchemy.orm import relationship
from app.db.base import Base


class Gym(Base):
    """Gym model for storing gym information"""

    __tablename__ = "gyms"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False, index=True)
    description = Column(Text, nullable=True)
    address = Column(String, nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    city = Column(String, nullable=False, index=True)
    state = Column(String, nullable=False)
    pincode = Column(String, nullable=False)
    images = Column(JSON, nullable=True, default=[])  # Array of image URLs
    rating = Column(Float, default=0.0, nullable=False)
    review_count = Column(Integer, default=0, nullable=False)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    equipment = relationship("Equipment", back_populates="gym", cascade="all, delete-orphan")
    amenities = relationship("Amenity", back_populates="gym", cascade="all, delete-orphan")
    slots = relationship("Slot", back_populates="gym", cascade="all, delete-orphan")
    bookings = relationship("Booking", back_populates="gym", cascade="all, delete-orphan")
    reviews = relationship("Review", back_populates="gym", cascade="all, delete-orphan")
    favorites = relationship("Favorite", back_populates="gym", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Gym {self.name} - {self.city}>"
