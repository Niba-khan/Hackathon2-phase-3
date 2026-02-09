from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from src.core.config import settings
from typing import List, Union


def setup_cors(app: FastAPI):
    """
    Configure CORS middleware for the application to allow requests from the frontend.
    """
    # Define allowed origins - specifically include the Next.js frontend
    origins = [
        "http://localhost:3000",  # Next.js frontend
        "http://127.0.0.1:3000",
        "http://localhost:8000",  # Self-origin for API testing
        "http://127.0.0.1:8000",
        "http://localhost:3001",
        "http://127.0.0.1:3001",
    ]
    
    # Add BETTER_AUTH_URLs if they exist
    if hasattr(settings, 'BETTER_AUTH_URL'):
        better_auth_urls = settings.BETTER_AUTH_URL
        if isinstance(better_auth_urls, str):
            origins.append(better_auth_urls)
        elif isinstance(better_auth_urls, list):
            origins.extend(better_auth_urls)
    
    # Remove duplicates while preserving order
    unique_origins = []
    for origin in origins:
        if origin not in unique_origins:
            unique_origins.append(origin)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=unique_origins,
        allow_credentials=True,
        allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS", "PATCH"],  # Explicitly allow methods
        allow_headers=["*"],  # Allow all headers
        # Expose authorization header for JWT
        expose_headers=["Access-Control-Allow-Origin", "Authorization", "Content-Type"],
    )