from pydantic_settings import BaseSettings
from typing import Optional, Union, List
from pydantic import Field, field_validator


class Settings(BaseSettings):
    PROJECT_NAME: str = "Task Management API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"

    # Database settings - will load from .env file
    DATABASE_URL: str = Field(default="sqlite+aiosqlite:///./tasks.db", env="DATABASE_URL")
    NEON_DB_URL: Optional[str] = Field(default=None, env="NEON_DB_URL")

    # Auth settings (if needed later)
    SECRET_KEY: str = Field(default="your-super-secret-key-change-in-production", env="SECRET_KEY")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # Better Auth settings (if needed later)
    BETTER_AUTH_SECRET: str = Field(default="your-better-auth-secret", env="BETTER_AUTH_SECRET")
    BETTER_AUTH_URL: Union[str, List[str]] = Field(default="http://localhost:3000", env="BETTER_AUTH_URL")

    # Frontend URL for CORS
    FRONTEND_URL: str = "http://localhost:3000"

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()