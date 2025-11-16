"""
Database models package
Import all models here so they're registered with SQLAlchemy
"""
from app.models.user import User, GenderEnum
from app.models.gym import Gym
from app.models.equipment import Equipment, EquipmentCategoryEnum
from app.models.amenity import Amenity
from app.models.slot import Slot
from app.models.booking import Booking, BookingTypeEnum, BookingStatusEnum
from app.models.payment import Payment, PaymentMethodEnum, PaymentStatusEnum
from app.models.review import Review
from app.models.favorite import Favorite
from app.models.otp import OTP

__all__ = [
    "User",
    "GenderEnum",
    "Gym",
    "Equipment",
    "EquipmentCategoryEnum",
    "Amenity",
    "Slot",
    "Booking",
    "BookingTypeEnum",
    "BookingStatusEnum",
    "Payment",
    "PaymentMethodEnum",
    "PaymentStatusEnum",
    "Review",
    "Favorite",
    "OTP",
]
