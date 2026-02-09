from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer
from sqlmodel.ext.asyncio.session import AsyncSession
from datetime import timedelta
from src.db.session import get_async_session
from src.auth.schemas import UserCreate, UserLogin, AuthResponse, Token
from src.auth.service import create_user, authenticate_user
from src.core.security import create_access_token
from src.core.config import settings
from src.db.models import User

router = APIRouter()

# Dependency to get database session
async def get_db():
    async with get_async_session() as session:
        yield session


@router.post("/signup", response_model=AuthResponse)
async def signup(user: UserCreate, db: AsyncSession = Depends(get_async_session)):
    """Register a new user."""
    try:
        # Create the user
        db_user = await create_user(db, user)

        # Create access token
        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": db_user.email}, expires_delta=access_token_expires
        )

        return AuthResponse(
            access_token=access_token,
            token_type="bearer",
            user=db_user
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred during user registration"
        )


@router.post("/register", response_model=AuthResponse)
async def register(user: UserCreate, db: AsyncSession = Depends(get_async_session)):
    """Register a new user (alias for signup)."""
    try:
        # Create the user
        db_user = await create_user(db, user)

        # Create access token
        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": db_user.email}, expires_delta=access_token_expires
        )

        return AuthResponse(
            access_token=access_token,
            token_type="bearer",
            user=db_user
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred during user registration"
        )


@router.post("/login", response_model=AuthResponse)
async def login(user_credentials: UserLogin, db: AsyncSession = Depends(get_async_session)):
    """Authenticate user and return access token."""
    user = await authenticate_user(
        db, user_credentials.email, user_credentials.password
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Create access token
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )

    return AuthResponse(
        access_token=access_token,
        token_type="bearer",
        user=user
    )


@router.post("/logout")
async def logout():
    """Logout user (client-side token removal)."""
    return {"message": "Successfully logged out"}