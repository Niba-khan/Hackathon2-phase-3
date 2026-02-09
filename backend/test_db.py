from src.db.session import AsyncSessionLocal
from src.auth.service import create_user
from src.auth.schemas import UserCreate
import asyncio

async def test_db():
    try:
        async with AsyncSessionLocal() as session:
            print('Database connection successful')
            
            # Try to create a test user
            user_data = UserCreate(email='test@example.com', password='password123')
            user = await create_user(session, user_data)
            print(f'Created user: {user.email}')
    except Exception as e:
        print(f'Database error: {e}')
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    asyncio.run(test_db())