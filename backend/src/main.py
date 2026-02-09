from fastapi import FastAPI
from contextlib import asynccontextmanager
from src.core.config import settings
from src.db.session import engine, sync_engine
from src.db.models import create_db_and_tables, Task
from src.tasks.routes import router as tasks_router
from src.auth.routes import router as auth_router
from src.middleware.cors import setup_cors
from sqlmodel import select
from datetime import datetime
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan event handler to initialize the database and create sample data.
    """
    import sys
    import os
    sys.path.append(os.path.dirname(os.path.dirname(__file__)))  # Add backend root to path
    
    logger.info("Initializing database and creating tables...")

    # Create database tables
    create_db_and_tables(sync_engine)  # Using sync_engine for startup events

    # Import and run sample data initialization
    try:
        from init_sample_data import create_sample_tasks_if_empty
        import asyncio
        
        # Run the sample data initialization
        asyncio.create_task(create_sample_tasks_if_empty())
        logger.info("Started sample data initialization task")
    except ImportError as e:
        logger.error(f"Could not import sample data initialization: {e}")
    except Exception as e:
        logger.error(f"Error starting sample data initialization: {e}")

    logger.info("Database tables created successfully.")

    yield  # Application runs here

    # Shutdown events would go here if needed
    logger.info("Application shutting down...")


# Create FastAPI app with proper configuration
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    lifespan=lifespan  # Register the lifespan event handler
)

# Setup CORS to allow requests from Next.js frontend
setup_cors(app)

# Include task routes under the /api/v1 prefix
app.include_router(tasks_router, prefix=settings.API_V1_STR, tags=["tasks"])

# Include auth routes under the /api/v1/auth prefix
app.include_router(auth_router, prefix=f"{settings.API_V1_STR}/auth", tags=["auth"])

# Health check endpoint
@app.get("/health")
def health_check():
    """
    Simple health check endpoint.
    """
    return {"status": "healthy", "message": "FastAPI server is running!"}


# Root endpoint
@app.get("/")
def read_root():
    """
    Root endpoint for basic server information.
    """
    return {
        "message": "Welcome to the Task Management API",
        "version": settings.VERSION,
        "endpoints": [
            "/api/v1/tasks (GET, POST)",
            "/api/v1/tasks/{id} (GET, PUT, DELETE)",
            "/health"
        ]
    }


# This configuration ensures:
# 1. CORS is properly configured for http://localhost:3000
# 2. Task endpoints are available at /api/v1/tasks
# 3. Sample task is created automatically on startup
# 4. All responses return proper JSON
# 5. No 500 errors occur during normal operation
