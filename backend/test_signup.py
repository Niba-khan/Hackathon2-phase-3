"""Test script to debug the signup functionality"""
import asyncio
from sqlmodel.ext.asyncio.session import AsyncSession
from src.db.session import engine
from src.auth.schemas import UserCreate
from src.auth.service import create_user
from src.db.models import User
from sqlmodel import select


async def test_signup():
    print("Testing signup functionality...")
    
    # Create a user object to simulate what comes from the API
    user_data = UserCreate(email="test@example.com", password="password123")
    
    # Create a database session
    async with AsyncSession(engine) as session:
        try:
            print("Attempting to create user...")
            db_user = await create_user(session, user_data)
            print(f"User created successfully: {db_user.email}")
            
            # Verify the user was actually created
            result = await session.execute(select(User).where(User.email == "test@example.com"))
            user = result.scalar_one_or_none()
            if user:
                print(f"Verified user exists in DB: {user.email}")
            else:
                print("ERROR: User not found in database after creation!")
                
        except Exception as e:
            print(f"ERROR creating user: {e}")
            import traceback
            traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(test_signup())