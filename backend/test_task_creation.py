from src.db.session import AsyncSessionLocal
from src.auth.service import get_user_by_email
from src.tasks.service import create_task
from src.tasks.schemas import TaskCreate
import asyncio

async def test_task_creation():
    try:
        async with AsyncSessionLocal() as session:
            # Get the user
            user = await get_user_by_email(session, 'testuser789@example.com')
            if user:
                print(f'Found user: {user.email}, ID: {user.id}')
                
                # Create a task for this user
                task_data = TaskCreate(title="Test Task", description="This is a test task")
                task = await create_task(session, task_data, user.id)
                print(f'Created task: {task.title}, ID: {task.id}')
            else:
                print('User not found')
    except Exception as e:
        print(f'Error: {e}')
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    asyncio.run(test_task_creation())