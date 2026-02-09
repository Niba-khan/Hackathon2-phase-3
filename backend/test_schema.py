from src.tasks.routes import AutoCreateTaskRequest
from pydantic import ValidationError

# Test the schema
try:
    request = AutoCreateTaskRequest(email="test@example.com", title="Test Task", description="Test Description")
    print("Schema validation passed:", request)
except ValidationError as e:
    print("Schema validation error:", e)