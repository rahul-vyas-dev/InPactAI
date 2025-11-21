from datetime import datetime
from app.db.db import AsyncSessionLocal
from app.models.models import User
from app.db.db import SessionLocal
from sqlalchemy import select


async def seed_db():
    users = [
        {
            "id": "aabb1fd8-ba93-4e8c-976e-35e5c40b809c",
            "username": "creator1",
            "email": "creator1@example.com",
            "password": "password123",
            "role": "creator",
            "bio": "Lifestyle and travel content creator",
            "profile_image": None,
            "created_at": datetime.utcnow()
        },
        {
            "id": "6dbfcdd5-795f-49c1-8f7a-a5538b8c6f6f",
            "username": "brand1",
            "email": "brand1@example.com",
            "password": "password123",
            "role": "brand",
            "bio": "Sustainable fashion brand looking for influencers",
            "profile_image": None,
            "created_at": datetime.utcnow()
        },
    ]
    session = SessionLocal()
    # Insert or update the users
   
    try:
        for data in users:
            result = session.execute(
                select(User).where(User.email == data["email"])
            ).scalar_one_or_none()

            if result:
                continue

            user = User(**data)
            session.add(user)
            print(f"Created user: {data['email']}")

        session.commit()
        print("Users seeded successfully!")

    except Exception as e:
        session.rollback()
        print("Seed error:", e)

    finally:
        session.close()