"""Mock API service for testing purposes.

Serves prepared responses for selected requests based on request fingerprints."""

from hashlib import blake2b
from os import path

import aiofiles
from fastapi import APIRouter, HTTPException, Request, status
from fastapi.responses import PlainTextResponse

# The directory where the response files are stored.
RESPONSE_DIR = "./responses"


def fingerprint(data: dict[str, str]) -> str:
    """Returns the fingerprint of the given dictionary."""
    hasher = blake2b(digest_size=16)  # Faster than SHA-256
    for k, v in sorted(data.items()):
        k_bytes = k.encode("utf-8")
        v_bytes = v.encode("utf-8")
        hasher.update(len(k_bytes).to_bytes(4, "big") + k_bytes)
        hasher.update(len(v_bytes).to_bytes(4, "big") + v_bytes)
    return hasher.hexdigest()


router = APIRouter()


@router.get("/api/{endpoint:path}", response_class=PlainTextResponse)
async def api_endpoint(endpoint: str, request: Request):
    """Serves the response matching the request's fingerprint."""

    # Build a dictionary from the query args and the request path.
    data = dict(request.query_params)
    data["/"] = endpoint

    # Generate fingerprint of the dictionary.
    filename = f"{fingerprint(data)}.txt"
    filepath = path.join(RESPONSE_DIR, filename)

    # Attempt to read and return the corresponding response file.
    try:
        async with aiofiles.open(filepath, mode="r", encoding="utf-8") as f:
            content = await f.read()
            return PlainTextResponse(content=content, media_type="text/plain")
    except FileNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"{filename} not found for {data}",
        ) from e
