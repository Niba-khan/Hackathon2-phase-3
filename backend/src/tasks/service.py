from datetime import datetime
from typing import List, Optional
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select
from sqlalchemy import asc, desc
from src.db.models import Task
from src.tasks.schemas import TaskCreate, TaskUpdate
from fastapi import HTTPException, status
from uuid import UUID


async def get_tasks(
    db: AsyncSession,
    skip: int = 0,
    limit: int = 100,
    sort_by: Optional[str] = None,
    sort_order: str = "desc",
    user_id: Optional[str] = None
) -> List[Task]:
    """
    Get all tasks with optional sorting and pagination.
    """
    query = select(Task)

    # Filter by user_id if provided
    if user_id:
        query = query.where(Task.user_id == user_id)

    # Apply sorting if specified
    if sort_by:
        # Map string field names to actual column attributes
        column_map = {
            "created_at": Task.created_at,
            "updated_at": Task.updated_at,
            "title": Task.title,
            "due_date": Task.due_date,
            "is_completed": Task.is_completed
        }

        if sort_by in column_map:
            column = column_map[sort_by]
            if sort_order.lower() == "asc":
                query = query.order_by(asc(column))
            else:
                query = query.order_by(desc(column))
    else:
        # Default sorting by created_at descending
        query = query.order_by(desc(Task.created_at))

    # Apply pagination
    query = query.offset(skip).limit(limit)

    result = await db.execute(query)
    return result.scalars().all()


async def get_task_by_id(db: AsyncSession, task_id: UUID) -> Optional[Task]:
    """
    Get a task by its ID.
    """
    result = await db.execute(select(Task).where(Task.id == task_id))
    return result.scalar_one_or_none()


async def create_task(db: AsyncSession, task: TaskCreate, user_id: str) -> Task:
    """
    Create a new task associated with a user.
    """
    db_task = Task(
        title=task.title,
        description=task.description,
        due_date=task.due_date,
        user_id=user_id
    )
    db.add(db_task)
    await db.commit()
    await db.refresh(db_task)
    return db_task


async def update_task(db: AsyncSession, task_id: UUID, task_update: TaskUpdate) -> Optional[Task]:
    """
    Update an existing task.
    """
    db_task = await get_task_by_id(db, task_id)
    if not db_task:
        return None
    
    # Prepare update data
    update_data = task_update.model_dump(exclude_unset=True)
    
    # Update the task
    for field, value in update_data.items():
        setattr(db_task, field, value)
    
    db_task.updated_at = datetime.utcnow()
    
    await db.commit()
    await db.refresh(db_task)
    return db_task


async def delete_task(db: AsyncSession, task_id: UUID) -> bool:
    """
    Delete a task by its ID.
    """
    db_task = await get_task_by_id(db, task_id)
    if not db_task:
        return False
    
    await db.delete(db_task)
    await db.commit()
    return True

