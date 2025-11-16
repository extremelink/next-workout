"""
Database seed script to populate initial data
"""
import sys
from datetime import datetime, date, time, timedelta
from sqlalchemy.orm import Session
from app.db.base import SessionLocal
from app.models import (
    Gym, Equipment, Amenity, Slot,
    EquipmentCategoryEnum
)


def seed_database():
    """Seed the database with initial data"""
    db: Session = SessionLocal()

    try:
        # Check if data already exists
        existing_gyms = db.query(Gym).count()
        if existing_gyms > 0:
            print(f"Database already contains {existing_gyms} gyms. Skipping seed.")
            return

        print("Starting database seeding...")

        # Sample gyms in Bangalore (Indranagar area)
        gyms_data = [
            {
                "name": "OneUp Fitness",
                "description": "Modern gym with state-of-the-art equipment and professional trainers",
                "address": "100ft road, Indranagar",
                "latitude": 12.9716,
                "longitude": 77.6412,
                "city": "Bengaluru",
                "state": "Karnataka",
                "pincode": "560038",
                "images": [
                    "https://images.unsplash.com/photo-1534438327276-14e5300c3a48",
                    "https://images.unsplash.com/photo-1540497077202-7c8a3999166f"
                ],
                "rating": 4.2,
                "review_count": 1300,
            },
            {
                "name": "Stealth Fitness",
                "description": "Premium fitness center with personal training options",
                "address": "100ft road, Indranagar",
                "latitude": 12.9720,
                "longitude": 77.6415,
                "city": "Bengaluru",
                "state": "Karnataka",
                "pincode": "560038",
                "images": [
                    "https://images.unsplash.com/photo-1571902943202-507ec2618e8f",
                    "https://images.unsplash.com/photo-1571902943202-507ec2618e8f"
                ],
                "rating": 4.2,
                "review_count": 1300,
            },
            {
                "name": "Fitness 247",
                "description": "24/7 gym with flexible timings and affordable rates",
                "address": "100ft road, Indranagar",
                "latitude": 12.9725,
                "longitude": 77.6418,
                "city": "Bengaluru",
                "state": "Karnataka",
                "pincode": "560038",
                "images": [
                    "https://images.unsplash.com/photo-1517836357463-d25dfeac3438",
                    "https://images.unsplash.com/photo-1517836357463-d25dfeac3438"
                ],
                "rating": 4.2,
                "review_count": 1300,
            },
            {
                "name": "Gold's Gym",
                "description": "International chain with world-class facilities",
                "address": "CMH Road, Indranagar",
                "latitude": 12.9710,
                "longitude": 77.6405,
                "city": "Bengaluru",
                "state": "Karnataka",
                "pincode": "560038",
                "images": [
                    "https://images.unsplash.com/photo-1517836357463-d25dfeac3438"
                ],
                "rating": 4.5,
                "review_count": 2100,
            },
            {
                "name": "Cult.fit Indranagar",
                "description": "Boutique fitness studio with group classes",
                "address": "12th Main, Indranagar",
                "latitude": 12.9730,
                "longitude": 77.6422,
                "city": "Bengaluru",
                "state": "Karnataka",
                "pincode": "560038",
                "images": [
                    "https://images.unsplash.com/photo-1534438327276-14e5300c3a48"
                ],
                "rating": 4.3,
                "review_count": 980,
            },
        ]

        # Equipment data (to be added to each gym)
        cardio_equipment = [
            "Treadmill", "Elliptical", "Rowing Machine", "Stationary Bike",
            "Stair Climber", "Assault Bike"
        ]

        strength_equipment = [
            "Flat Bench Press", "Inclined Bench Press", "Declined Bench Press",
            "Squat Rack", "Smith Machine", "Leg Extension", "Leg Press",
            "Cable Machine", "Dumbbells", "Barbell Set", "Lat Pulldown"
        ]

        # Amenities data
        amenities_list = [
            "AC", "Parking", "Locker Room", "Posing Room", "Free Wifi",
            "Sauna", "Steam Bath", "Shower", "Water Cooler", "First Aid"
        ]

        # Create gyms
        created_gyms = []
        for gym_data in gyms_data:
            gym = Gym(**gym_data)
            db.add(gym)
            db.flush()  # Get the gym ID
            created_gyms.append(gym)

            # Add cardio equipment
            for equip_name in cardio_equipment:
                equipment = Equipment(
                    gym_id=gym.id,
                    name=equip_name,
                    category=EquipmentCategoryEnum.CARDIO,
                    quantity=5 if "Treadmill" in equip_name else 3,
                    is_available=True
                )
                db.add(equipment)

            # Add strength equipment
            for equip_name in strength_equipment:
                equipment = Equipment(
                    gym_id=gym.id,
                    name=equip_name,
                    category=EquipmentCategoryEnum.STRENGTH,
                    quantity=2 if "Machine" in equip_name else 1,
                    is_available=True
                )
                db.add(equipment)

            # Add amenities
            for amenity_name in amenities_list:
                amenity = Amenity(
                    gym_id=gym.id,
                    name=amenity_name,
                    is_available=True
                )
                db.add(amenity)

            # Add slots for next 7 days
            for day_offset in range(7):
                slot_date = date.today() + timedelta(days=day_offset)

                # Morning slots (6 AM - 12 PM)
                for hour in range(6, 12, 2):  # Every 2 hours
                    slot = Slot(
                        gym_id=gym.id,
                        date=slot_date,
                        start_time=time(hour, 0),
                        end_time=time(hour + 2, 0),
                        capacity=20,
                        available_slots=20,
                        price_self_training=299.0,
                        price_personal_training=599.0,
                        is_available=True
                    )
                    db.add(slot)

                # Evening slots (4 PM - 10 PM)
                for hour in range(16, 22, 2):  # Every 2 hours
                    slot = Slot(
                        gym_id=gym.id,
                        date=slot_date,
                        start_time=time(hour, 0),
                        end_time=time(hour + 2, 0),
                        capacity=25,
                        available_slots=25,
                        price_self_training=299.0,
                        price_personal_training=599.0,
                        is_available=True
                    )
                    db.add(slot)

            print(f"Created gym: {gym.name}")

        # Commit all changes
        db.commit()
        print(f"\n✅ Successfully seeded database with {len(created_gyms)} gyms!")
        print(f"   - Equipment items added for each gym")
        print(f"   - Amenities added for each gym")
        print(f"   - Time slots created for next 7 days")

    except Exception as e:
        print(f"❌ Error seeding database: {e}")
        db.rollback()
        sys.exit(1)
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
