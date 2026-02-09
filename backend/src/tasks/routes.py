from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel.ext.asyncio.session import AsyncSession
from typing import List, Optional
from datetime import datetime
from src.db.session import get_async_session
from src.tasks.schemas import TaskCreate, TaskUpdate, TaskResponse
from src.tasks.service import (
    get_tasks, get_task_by_id, create_task,
    update_task, delete_task
)
from src.auth.service import get_current_user
from src.db.models import User
from uuid import UUID

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/", response_model=List[TaskResponse])
async def read_tasks(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_async_session),
    skip: int = 0,
    limit: int = 100,
    sortBy: Optional[str] = None,
    sortOrder: Optional[str] = "desc"
):
    """
    Get all tasks with optional sorting and pagination.
    Query parameters:
    - sortBy: Field to sort by (created_at/createdAt, updated_at/updatedAt, title, due_date/dueDate, is_completed/isCompleted)
    - sortOrder: Sort order (asc or desc)
    """
    # Convert camelCase to snake_case for internal processing
    sort_field_mapping = {
        "createdAt": "created_at",
        "updatedAt": "updated_at", 
        "dueDate": "due_date",
        "isCompleted": "is_completed"
    }
    
    # Use the mapping if the field is in camelCase
    internal_sort_by = sort_field_mapping.get(sortBy, sortBy) if sortBy else None

    # Validate sort parameters
    allowed_sort_fields = ["created_at", "updated_at", "title", "due_date", "is_completed", 
                          "createdAt", "updatedAt", "dueDate", "isCompleted"]
    if sortBy and internal_sort_by not in ["created_at", "updated_at", "title", "due_date", "is_completed"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid sort field. Allowed values: {allowed_sort_fields}"
        )

    if sortOrder not in ["asc", "desc"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid sort order. Use 'asc' or 'desc'."
        )

    tasks = await get_tasks(db, skip=skip, limit=limit, sort_by=internal_sort_by, sort_order=sortOrder, user_id=current_user.id)
    return tasks


@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_new_task(
    task: TaskCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_async_session)
):
    """
    Create a new task.
    Expected JSON body:
    {
      "title": "Task title",
      "description": "Task description (optional)",
      "due_date": "2026-02-20T10:00:00 (optional)"
    }
    """
    try:
        db_task = await create_task(db, task, current_user.id)
        return db_task
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating task: {str(e)}"
        )


@router.get("/{task_id}", response_model=TaskResponse)
async def read_task(
    task_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_async_session)
):
    """
    Get a specific task by ID.
    """
    db_task = await get_task_by_id(db, task_id)
    if not db_task or db_task.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    return db_task


@router.put("/{task_id}", response_model=TaskResponse)
async def update_existing_task(
    task_id: UUID,
    task_update: TaskUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_async_session)
):
    """
    Update an existing task.
    """
    db_task = await get_task_by_id(db, task_id)
    if not db_task or db_task.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    db_task = await update_task(db, task_id, task_update)
    return db_task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_existing_task(
    task_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_async_session)
):
    """
    Delete a task by ID.
    """
    db_task = await get_task_by_id(db, task_id)
    if not db_task or db_task.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    success = await delete_task(db, task_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    return {"message": "Task deleted successfully"}