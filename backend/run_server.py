import sys
import os
sys.path.insert(0, '.')

from src.main import app
from uvicorn import Config, Server

if __name__ == "__main__":
    config = Config(app=app, host="127.0.0.1", port=8000, log_level="info")
    server = Server(config=config)
    
    print("Starting server...")
    try:
        import asyncio
        asyncio.run(server.serve())
    except KeyboardInterrupt:
        print("Server stopped.")
    except Exception as e:
        print(f"Server error: {e}")
        import traceback
        traceback.print_exc()