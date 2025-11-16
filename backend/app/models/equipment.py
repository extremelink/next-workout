"""
Equipment model
"""
import uuid
from sqlalchemy import Column, String, Integer, Boolean, Enum, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base
import enum


class EquipmentCategoryEnum(enum.Enum):
    """Equipment category enumeration"""
    CARDIO = "Cardio"
    STRENGTH = "Strength"


class Equipment(Base):
    """Equipment model for storing gym equipment information"""

    __tablename__ = "equipment"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    gym_id = Column(String, ForeignKey("gyms.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String, nullable=False)
    category = Column(Enum(EquipmentCategoryEnum), nullable=False, index=True)
    quantity = Column(Integer, default=1, nullable=False)
    is_available = Column(Boolean, default=True, nullable=False)

    # Relationships
    gym = relationship("Gym", back_populates="equipment")

    def __repr__(self):
        return f"<Equipment {self.name} - {self.category.value}>"
