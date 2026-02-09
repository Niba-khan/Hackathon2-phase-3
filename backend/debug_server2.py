import sys
import os
import asyncio
import logging
from contextlib import redirect_stderr
from io import StringIO

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Capture stderr to see any errors
stderr_capture = StringIO()
original_stderr = sys.stderr

try:
    from src.main import app
    import uvicorn
    
    print("Starting server...")
    # Temporarily redirect stderr to capture errors
    sys.stderr = stderr_capture
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info", access_log=True)
except ImportError as e:
    print(f"Import error: {e}")
    import traceback
    traceback.print_exc()
except Exception as e:
    print(f"Server error: {e}")
    import traceback
    traceback.print_exc()
finally:
    # Restore stderr
    sys.stderr = original_stderr
    # Print any captured stderr
    captured = stderr_capture.getvalue()
    if captured:
        print("Captured stderr:")
        print(captured)