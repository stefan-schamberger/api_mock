"""FastAPI service for various endpoints."""

from fastapi import FastAPI

from .ai_router import router as ai
from .api_mock import router as api

app = FastAPI()
app.include_router(ai, prefix="/v1", tags=["AI Proxy"])
app.include_router(api, prefix="/api", tags=["API Mock"])
