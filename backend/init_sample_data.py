#!/usr/bin/env python3
"""
Script to initialize the database with sample data if it's empty.
This addresses the requirement to automatically create a sample task when the DB is empty.
"""

import asyncio
import sys
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession
from datetime import datetime
from src.db.session import get_async_session, engine
from src.db.models import Task, User
from src.core.config import settings
from uuid import uuid4
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def create_sample_user():
    """Create a sample user if none exists."""
    async with AsyncSession(engine) as session:
        # Check if any users exist
        result = await session.exec(select(User))
        existing_users = result.all()
        
        if not existing_users:
            # Create a sample user
            sample_user = User(
                id=str(uuid4()),
                email="sample@example.com",
                hashed_password="$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW"  # bcrypt hash for "password123"
            )
            session.add(sample_user)
            await session.commit()
            await session.refresh(sample_user)
            logger.info(f"Created sample user with ID: {sample_user.id}")
            return sample_user.id
        else:
            # Return the first user's ID
            return existing_users[0].id


async def create_sample_tasks_if_empty():
    """Create sample tasks if the tasks table is empty."""
    async with AsyncSession(engine) as session:
        # Check if any tasks exist
        result = await session.exec(select(Task))
        existing_tasks = result.all()
        
        if not existing_tasks:
            # Get or create a sample user
            user_id = await create_sample_user()
            
            # Create a sample task
            sample_task = Task(
                id=str(uuid4()),
                title="Sample Task",
                description="This is an auto-created task",
                due_date=datetime.fromisoformat("2026-02-20"),
                user_id=user_id
            )
            session.add(sample_task)
            await session.commit()
            await session.refresh(sample_task)
            logger.info(f"Created sample task with ID: {sample_task.id}")
            logger.info(f"Sample task: {sample_task.title}")
        else:
            logger.info(f"Found {len(existing_tasks)} existing tasks, skipping sample task creation")


async def main():
    """Main function to run the sample data initialization."""
    logger.info("Starting sample data initialization...")
    
    try:
        await create_sample_tasks_if_empty()
        logger.info("Sample data initialization completed successfully!")
    except Exception as e:
        logger.error(f"Error during sample data initialization: {e}")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())