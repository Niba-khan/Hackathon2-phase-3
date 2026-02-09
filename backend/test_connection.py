#!/usr/bin/env python3
"""Test script to check database connection and signup functionality"""

import asyncio
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sqlmodel import SQLModel
from sqlmodel.ext.asyncio.session import AsyncSession
from src.db.session import engine
from src.auth.service import create_user
from src.auth.schemas import UserCreate

async def test_database():
    print("Testing database connection...")
    
    try:
        # Test basic connection
        async with engine.begin() as conn:
            print("[OK] Database connection successful")
            
        # Test creating tables
        async with engine.begin() as conn:
            await conn.run_sync(SQLModel.metadata.create_all)
        print("[OK] Tables created successfully")
        
        # Test creating a user
        async with AsyncSession(engine) as session:
            user_data = UserCreate(email="test@example.com", password="password123")
            user = await create_user(session, user_data)
            print(f"[OK] User created successfully: {user.email}")
            
    except Exception as e:
        print(f"[ERROR] Error: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    print("All tests passed!")
    return True

if __name__ == "__main__":
    asyncio.run(test_database())