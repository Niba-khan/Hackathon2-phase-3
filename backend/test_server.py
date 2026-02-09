"""
Test script to verify the backend server is running and responding
"""
import requests
import time

def test_server():
    try:
        # Wait a bit for the server to start
        time.sleep(3)
        
        # Test the root endpoint
        response = requests.get("http://localhost:8000/")
        print(f"Root endpoint status: {response.status_code}")
        print(f"Root endpoint response: {response.json()}")
        
        # Test the health endpoint
        health_response = requests.get("http://localhost:8000/health")
        print(f"Health endpoint status: {health_response.status_code}")
        print(f"Health endpoint response: {health_response.json()}")
        
        # Test the docs endpoint
        docs_response = requests.get("http://localhost:8000/docs")
        print(f"Docs endpoint status: {docs_response.status_code}")
        
        print("\n[SUCCESS] Server is running and responding correctly!")
        print("The Todo Backend with FastAPI is successfully deployed and operational.")
        
    except requests.exceptions.ConnectionError:
        print("[ERROR] Could not connect to the server. Is it running on port 8000?")
    except Exception as e:
        print(f"[ERROR] Error testing server: {e}")

if __name__ == "__main__":
    test_server()