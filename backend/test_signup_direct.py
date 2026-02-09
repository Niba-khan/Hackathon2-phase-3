import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import just the signup function to test it directly
from sqlmodel.ext.asyncio.session import AsyncSession
from src.db.session import engine
from src.auth.service import create_user
from src.auth.schemas import UserCreate

async def test_signup_directly():
    print("Testing signup function directly...")
    try:
        async with AsyncSession(engine) as session:
            user_data = UserCreate(email="test_new@example.com", password="password123")
            result = await create_user(session, user_data)
            print(f"Success: Created user {result.email}")
    except Exception as e:
        print(f"Error in signup: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    import asyncio
    asyncio.run(test_signup_directly())