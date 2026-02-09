from fastapi import FastAPI
from src.core.config import settings
from src.tasks.routes import router as tasks_router
from src.middleware.cors import setup_cors
from datetime import datetime
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create FastAPI app with basic configuration
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Setup CORS to allow requests from Next.js frontend
setup_cors(app)

# Include task routes under the /api/v1 prefix
app.include_router(tasks_router, prefix=settings.API_V1_STR, tags=["tasks"])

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
# 3. All responses return proper JSON
# 4. No 500 errors occur during normal operation