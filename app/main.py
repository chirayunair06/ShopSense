from fastapi import FastAPI
from app.db import client

app = FastAPI(title="ShopSense API")        # create the app

@app.get("/health")                         # handle GET requests to /health
async def health():
    await client.admin.command("ping")      # ask MongoDB "are you there?"
    return {"status": "ok", "database": "connected"}