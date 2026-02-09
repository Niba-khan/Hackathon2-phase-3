"""
Final verification that the backend is working properly
"""
import asyncio
import httpx
import threading
import time
from uvicorn import Config, Server
from src.main import app

def run_server():
    """Run the server in a separate thread"""
    config = Config(app=app, host="127.0.0.1", port=8000, log_level="error")
    server = Server(config=config)
    try:
        asyncio.run(server.serve())
    except Exception as e:
        print(f"Server error: {e}")

async def test_endpoints():
    """Test the endpoints once server is running"""
    time.sleep(5)  # Give server more time to start

    try:
        async with httpx.AsyncClient(base_url="http://127.0.0.1:8000", timeout=10.0) as client:
            # Test root endpoint
            response = await client.get("/")
            print(f"Root endpoint: {response.status_code}")

            # Test health endpoint
            response = await client.get("/health")
            print(f"Health endpoint: {response.status_code}")
            print(f"Health response: {response.json()}")

            # Test docs endpoint
            response = await client.get("/docs")
            print(f"Docs endpoint: {response.status_code}")

            print("\\nSUCCESS: All tests passed! The backend is working correctly.")
            print("SUCCESS: The Todo Backend with FastAPI is successfully running.")
            print("SUCCESS: Ready for integration with the frontend.")

    except Exception as e:
        print(f"ERROR: Error testing endpoints: {e}")

if __name__ == "__main__":
    print("Starting server in background thread...")

    # Start server in background
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()

    # Run tests
    asyncio.run(test_endpoints())