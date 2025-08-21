import os
from datetime import datetime, timezone

from fastapi import FastAPI, Query, Request
from fastapi.responses import PlainTextResponse
from fastapi.middleware.cors import CORSMiddleware

from motor.motor_asyncio import AsyncIOMotorClient

# --- Config ---
MONGODB_URI = os.getenv("MONGODB_URI", "dummy")
DB_NAME = os.getenv("DB_NAME", "dummy")   # choose any db name; "app" by default

app = FastAPI()

# Allow cross-origin requests (frontend on another port/domain)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Mongo client (reuse across invocations) ---
_mongo_client: AsyncIOMotorClient | None = None

def get_mongo_client() -> AsyncIOMotorClient:
    global _mongo_client
    if _mongo_client is None:
        if not MONGODB_URI:
            raise RuntimeError("MONGODB_URI is not set")
        _mongo_client = AsyncIOMotorClient(MONGODB_URI)
    return _mongo_client

def get_collection():
    client = get_mongo_client()
    db = client[DB_NAME]
    return db["greetings"]

@app.get("/greet", response_class=PlainTextResponse)
async def greet(request: Request, name: str = Query("world")):
    """Return 'Hello, <name>!' and log the greeting to MongoDB."""
    greeting = f"Hello, {name}!"
    # Record the greeting
    try:
        print("Getting collection!?")
        col = get_collection()
        print("Got it!")
        doc = {
            "name": name,
            "greeting": greeting,
            "created_at": datetime.now(timezone.utc),
            "client_host": request.client.host if request.client else None,
            "user_agent": request.headers.get("user-agent"),
            "path": str(request.url.path),
            "query": dict(request.query_params),
        }
        await col.insert_one(doc)
        print("inserted!?")
    except Exception as e:
        # Don't fail the greeting if logging fails; you can tighten this later.
        # In production you might want to log this to stderr.
        print("Failed, oh no!")
        print(e)
        pass
    return greeting

# Local dev entrypoint:
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("index:app", host="127.0.0.1", port=5000, reload=True)
