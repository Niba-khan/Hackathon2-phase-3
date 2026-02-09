from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime
from uuid import uuid4
from sqlalchemy import DateTime
from sqlalchemy.sql import func


class User(SQLModel, table=True):
    """
    User model representing a user in the system.
    """
    __tablename__ = "users"

    id: str = Field(default_factory=lambda: str(uuid4()), primary_key=True)
    email: str = Field(unique=True, index=True, max_length=255)
    hashed_password: str = Field(max_length=255)
    created_at: datetime = Field(default_factory=datetime.utcnow, sa_type=DateTime)
    updated_at: Optional[datetime] = Field(default=None, sa_type=DateTime)


class Task(SQLModel, table=True):
    """
    Task model representing a task in the system.
    """
    __tablename__ = "tasks"

    id: str = Field(default_factory=lambda: str(uuid4()), primary_key=True)
    title: str = Field(min_length=1, max_length=255)
    description: Optional[str] = Field(default=None, max_length=1000)
    due_date: Optional[datetime] = Field(sa_type=DateTime)
    is_completed: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow, sa_type=DateTime)
    updated_at: Optional[datetime] = Field(default=None, sa_type=DateTime)
    # Foreign key to link task to user (when authentication is implemented)
    user_id: Optional[str] = Field(default=None, foreign_key="users.id")


# Create the database tables
def create_db_and_tables(sync_engine):
    """
    Create database tables if they don't exist.
    """
    SQLModel.metadata.create_all(bind=sync_engine)