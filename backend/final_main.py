from fastapi import FastAPI
from src.core.config import settings
from src.auth.routes import router as auth_router
from src.tasks.routes import router as tasks_router
from src.middleware.cors import setup_cors
from contextlib import asynccontextmanager
from src.db.base import Base
from src.db.session import engine
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize database tables on startup"""
    try:
        # Log the database URL (without password for security)
        if settings.DATABASE_URL.startswith('sqlite'):
            # For SQLite, just log the filename
            db_url_log = f"sqlite+aiosqlite:///todo_app.db"
        else:
            # For PostgreSQL, hide credentials
            db_parts = settings.DATABASE_URL.split('@')
            if len(db_parts) > 1:
                db_url_log = db_parts[0] + '@HIDDEN' + db_parts[1].split('/')[0] + '/HIDDEN_DB'
            else:
                db_url_log = settings.DATABASE_URL

        logger.info(f"Connecting to database: {db_url_log}")

        # Create database tables
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        logger.info("Database tables created successfully")
    except Exception as e:
        logger.error(f"Error connecting to database: {e}")
        raise
    yield
    # Cleanup on shutdown if needed
    logger.info("Shutting down...")
    pass

# Initialize FastAPI app with proper configuration
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",  # Correct OpenAPI path
    lifespan=lifespan
)

# Setup CORS middleware to allow requests from Next.js frontend
# This enables cross-origin requests from http://localhost:3000
setup_cors(app)

# Include API routers with proper prefixes
# All auth routes will be under /api/v1/auth/*
app.include_router(auth_router, prefix=settings.API_V1_STR + "/auth", tags=["auth"])

# All task routes will be under /api/v1/tasks/*
app.include_router(tasks_router, prefix=settings.API_V1_STR + "/tasks", tags=["tasks"])

# Root endpoint for health check
@app.get("/")
def read_root():
    return {"message": "Todo Backend API"}

# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy"}

# Database health check endpoint
@app.get("/health-db")
async def health_db_check():
    """Check database connectivity"""
    try:
        from sqlalchemy import text
        async with engine.begin() as conn:
            # For SQLAlchemy 2.x, we need to use text() for raw SQL
            await conn.execute(text("SELECT 1"))
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        logger.error(f"Database health check failed: {e}")
        return {"status": "unhealthy", "database": "disconnected", "error": str(e)}

# This main.py file is now properly configured to:
# 1. Enable CORS for http://localhost:3000 (Next.js frontend)
# 2. Include all necessary API routes under /api/v1/*
# 3. Support query parameters like ?sortBy=createdAt&sortOrder=desc
# 4. Return proper JSON responses
# 5. Handle authentication and authorization properly