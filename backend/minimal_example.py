from fastapi import FastAPI
from contextlib import asynccontextmanager
import asyncio
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Simple in-memory storage for demonstration
fake_items_db = [{"name": "Item One"}, {"name": "Item Two"}]

app = FastAPI(title="Minimal FastAPI Example")

@app.get("/")
async def read_root():
    return {"message": "FastAPI is working correctly!"}

@app.get("/items/")
async def read_items(skip: int = 0, limit: int = 100):
    return fake_items_db[skip : skip + limit]

@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str = None):
    if item_id >= len(fake_items_db):
        return {"error": "Item not found"}
    item = fake_items_db[item_id]
    return {"item": item, "q": q}

@app.post("/items/")
async def create_item(name: str):
    fake_items_db.append({"name": name})
    return {"message": f"Item '{name}' created successfully"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)