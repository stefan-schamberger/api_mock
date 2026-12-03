"""Local OpenAI service.

Forwards requests to the real AI backend.
Restricts to a specific model and keeps the paid API key a secret."""

import logging

from fastapi import APIRouter, HTTPException, Request, status
from fastapi.responses import StreamingResponse

from .client import client, lifespan

# The real AI backend URL to proxy requests to.
# Currently pointing to the turbo-fieldfare service running on my macbook.
BACKEND_URL = "http://127.0.0.1:7000/v1/chat/completions"
# The real AI backend API key that is paid for.
# Currently not required for the turbo-fieldfare service.
BACKEND_KEY = "not-required"
# The target model that this router will proxy requests to.
# Currently the Gemma4 model.
TARGET_MODEL = "gemma-4-26b-a4b-it"
# The local API key that clients must use to access this router.
# Cuurently my 'very secret key'.
LOCAL_API_KEY = "my-secret-key"

logger = logging.getLogger(__name__)
router = APIRouter(lifespan=lifespan)


@router.get("/models")
async def list_models(request: Request):
    """Returns the list of available models."""
    auth_header = request.headers.get("Authorization")
    if auth_header != f"Bearer {LOCAL_API_KEY}":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API Key",
        )

    return {
        "object": "list",
        "data": [
            {
                "id": TARGET_MODEL,
                "object": "model",
                "created": 1677721600,
                "owned_by": "turbo-fieldfare",
            }
        ],
    }


@router.post("/chat/completions")
async def proxy_chat(request: Request):
    """Forwards the request to the real AI backend with a specific model and the API key set."""

    auth_header = request.headers.get("Authorization")
    if auth_header != f"Bearer {LOCAL_API_KEY}":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API Key",
        )

    body = await request.json()
    body["model"] = TARGET_MODEL

    async def response_generator():
        try:
            async with client.stream(
                "POST",
                BACKEND_URL,
                json=body,
                headers={"Authorization": f"Bearer {BACKEND_KEY}"},
            ) as response:
                async for chunk in response.aiter_bytes():
                    yield chunk
        except HTTPException as e:
            logger.error("Error proxying request: %s", e.detail)

    is_stream = body.get("stream", False)
    return StreamingResponse(
        response_generator(),
        media_type="text/event-stream" if is_stream else "application/json",
    )
