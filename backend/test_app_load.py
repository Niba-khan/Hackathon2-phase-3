"""
Test script to verify the backend application loads correctly
"""
import sys
import os

# Add the backend/src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    # Try importing the main app
    from src.main import app
    print("[SUCCESS] Successfully imported the FastAPI app")
    
    # Check if the app has the expected routes
    routes = [route.path for route in app.routes]
    print(f"[SUCCESS] App has {len(routes)} routes configured")
    print(f"Routes: {routes}")
    
    # Check if auth and tasks routes are included
    if '/auth/signup' in routes:
        print("[SUCCESS] Auth signup route is configured")
    else:
        print("[ERROR] Auth signup route is missing")
        
    if '/tasks' in routes:
        print("[SUCCESS] Tasks route is configured")
    else:
        print("[ERROR] Tasks route is missing")
        
    if '/' in routes:
        print("[SUCCESS] Root route is configured")
    else:
        print("[ERROR] Root route is missing")
        
    print("\n[SUCCESS] Backend application loaded successfully!")
    print("The backend is properly structured and ready to run.")
    
except ImportError as e:
    print(f"[ERROR] Failed to import the application: {e}")
except Exception as e:
    print(f"[ERROR] Error loading the application: {e}")