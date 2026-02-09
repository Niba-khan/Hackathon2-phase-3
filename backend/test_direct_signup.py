#!/usr/bin/env python3
"""Test script to directly test the signup functionality"""

import asyncio
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sqlmodel.ext.asyncio.session import AsyncSession
from src.db.session import engine
from src.auth.service import create_user
from src.auth.schemas import UserCreate
from src.auth.routes import signup
from fastapi import HTTPException


async def test_direct_signup():
    print("Testing direct signup function...")
    
    try:
        # Create a user directly using the signup function
        async with AsyncSession(engine) as session:
            user_data = UserCreate(email="direct_test@example.com", password="password123")
            
            # Call the signup function directly
            result = await signup(user_data, session)
            print(f"✓ Direct signup successful: {result.user.email}")
            
    except HTTPException as he:
        print(f"HTTP Exception: {he.detail} (Status: {he.status_code})")
        return False
    except Exception as e:
        print(f"✗ Error in direct signup: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    print("Direct signup test passed!")
    return True


if __name__ == "__main__":
    asyncio.run(test_direct_signup())