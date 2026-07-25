# pyrefly: ignore [missing-import]
"""Simple FastAPI service that provides the current server time."""
from fastapi import FastAPI
from datetime import datetime

app = FastAPI()

@app.get("/time")
async def get_time():
    """Return the current server time in ISO 8601 format."""
    return {"current_time": datetime.now().isoformat()}
