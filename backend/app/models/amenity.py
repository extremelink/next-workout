"""
Amenity model
"""
import uuid
from sqlalchemy import Column, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base


class Amenity(Base):
    """Amenity model for storing gym amenities"""

    __tablename__ = "amenities"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    gym_id = Column(String, ForeignKey("gyms.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String, nullable=False)
    is_available = Column(Boolean, default=True, nullable=False)

    # Relationships
    gym = relationship("Gym", back_populates="amenities")

    def __repr__(self):
        return f"<Amenity {self.name}>"
