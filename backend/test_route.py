import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fastapi.testclient import TestClient
from fastapi import FastAPI
from src.core.config import settings
from src.auth.routes import router as auth_router
from src.middleware.cors import setup_cors

# Create a minimal app with just the auth routes
app = FastAPI()
setup_cors(app)
app.include_router(auth_router, prefix=settings.API_V1_STR + "/auth", tags=["auth"])

# Add a simple root endpoint for testing
@app.get("/")
def read_root():
    return {"message": "Test API"}

client = TestClient(app)

print("Testing signup endpoint with TestClient...")

# Test the route exists
response = client.get("/api/v1/openapi.json")
print(f"OpenAPI endpoint status: {response.status_code}")

# Test the signup endpoint
response = client.post("/api/v1/auth/signup", json={"email": "test@example.com", "password": "password123"})
print(f"Signup endpoint status: {response.status_code}")
print(f"Response: {response.text}")