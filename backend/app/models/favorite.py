"""
Favorite model
"""
import uuid
from datetime import datetime
from sqlalchemy import Column, String, ForeignKey, DateTime, UniqueConstraint
from sqlalchemy.orm import relationship
from app.db.base import Base


class Favorite(Base):
    """Favorite model for storing user's favorite gyms"""

    __tablename__ = "favorites"
    __table_args__ = (
        UniqueConstraint('user_id', 'gym_id', name='unique_user_gym_favorite'),
    )

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    gym_id = Column(String, ForeignKey("gyms.id", ondelete="CASCADE"), nullable=False, index=True)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User", back_populates="favorites")
    gym = relationship("Gym", back_populates="favorites")

    def __repr__(self):
        return f"<Favorite user:{self.user_id} gym:{self.gym_id}>"
