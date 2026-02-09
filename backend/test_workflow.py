"""
Test suite for the complete user workflow:
signup → login → create task → toggle task → delete task
"""

import pytest
from fastapi.testclient import TestClient
from src.main import app
from src.db.session import get_async_session
from src.db.models import User, Task
from unittest.mock import patch


@pytest.fixture
def client():
    """Create a test client for the API."""
    return TestClient(app)


def test_complete_user_workflow(client):
    """
    Test the complete user workflow:
    signup → login → create task → toggle task → delete task
    """
    
    # Step 1: Signup
    signup_response = client.post(
        "/auth/signup",
        json={
            "email": "test@example.com",
            "password": "securepassword123"
        }
    )
    assert signup_response.status_code == 200
    signup_data = signup_response.json()
    assert "access_token" in signup_data
    assert signup_data["token_type"] == "bearer"
    
    # Store the token for subsequent requests
    token = signup_data["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # Step 2: Login (would normally be used when session expires)
    login_response = client.post(
        "/auth/login",
        json={
            "email": "test@example.com",
            "password": "securepassword123"
        }
    )
    assert login_response.status_code == 200
    login_data = login_response.json()
    assert "access_token" in login_data
    
    # Step 3: Create a task
    task_response = client.post(
        "/tasks/",
        headers=headers,
        json={
            "title": "Test task",
            "description": "This is a test task"
        }
    )
    assert task_response.status_code == 200
    task_data = task_response.json()
    assert task_data["title"] == "Test task"
    assert task_data["description"] == "This is a test task"
    assert task_data["is_completed"] is False
    task_id = task_data["id"]
    
    # Step 4: Toggle task completion status
    toggle_response = client.patch(
        f"/tasks/{task_id}/toggle",
        headers=headers
    )
    assert toggle_response.status_code == 200
    toggle_data = toggle_response.json()
    assert toggle_data["id"] == task_id
    assert toggle_data["is_completed"] is True  # Should now be completed
    
    # Toggle again to set it back to incomplete
    toggle_response2 = client.patch(
        f"/tasks/{task_id}/toggle",
        headers=headers
    )
    assert toggle_response2.status_code == 200
    toggle_data2 = toggle_response2.json()
    assert toggle_data2["id"] == task_id
    assert toggle_data2["is_completed"] is False  # Should now be incomplete
    
    # Step 5: Delete the task
    delete_response = client.delete(
        f"/tasks/{task_id}",
        headers=headers
    )
    assert delete_response.status_code == 200
    delete_data = delete_response.json()
    assert delete_data["message"] == "Task deleted successfully"
    
    print("✓ Complete user workflow test passed!")


if __name__ == "__main__":
    # This would be run with pytest, but for demonstration purposes:
    print("This is a conceptual test file demonstrating the complete user workflow.")
    print("In a real implementation, you would run: pytest test_workflow.py")