"""A client for making requests to another service."""

from contextlib import asynccontextmanager

import httpx
from fastapi import FastAPI

client = httpx.AsyncClient(timeout=120.0)


@asynccontextmanager
async def lifespan(app: FastAPI):  # pylint: disable=unused-argument
    """Lifespan context manager for the FastAPI app. Code before yield is executed on startup, and
    code after yield is executed on shutdown."""

    # Startup: The client is already initialized, do nothing.

    yield

    # Shutdown: Close the client when the server stops.
    await client.aclose()
