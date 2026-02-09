from uvicorn import Config, Server
from src.main import app
import asyncio

if __name__ == "__main__":
    config = Config(app=app, host="127.0.0.1", port=8000, log_level="debug")
    server = Server(config=config)
    print("Starting server...")
    try:
        asyncio.run(server.serve())
    except Exception as e:
        print(f"Server error: {e}")
        import traceback
        traceback.print_exc()