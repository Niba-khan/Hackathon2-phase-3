from src.db.session import AsyncSessionLocal
from src.auth.service import get_user_by_email
import asyncio

async def test_user_lookup():
    try:
        async with AsyncSessionLocal() as session:
            # Try to find the user we created earlier
            user = await get_user_by_email(session, 'testuser789@example.com')
            if user:
                print(f'Found user: {user.email}, ID: {user.id}')
            else:
                print('User not found')
                
                # Let's try to list all users
                from sqlalchemy import select
                from src.db.models import User
                result = await session.execute(select(User))
                users = result.scalars().all()
                print(f'Total users in DB: {len(users)}')
                for u in users:
                    print(f'  - {u.email} ({u.id})')
    except Exception as e:
        print(f'Error: {e}')
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    asyncio.run(test_user_lookup())