"""Thin, auditable client for the event-provided Param 2 embeddings endpoint."""
from __future__ import annotations

import os
from typing import Any

import httpx


class Param2ConfigurationError(RuntimeError):
    pass


class Param2APIError(RuntimeError):
    pass


def configured() -> bool:
    return bool(os.getenv("PARAM2_API_KEY") and os.getenv("PARAM2_EMBEDDINGS_URL"))


async def embed(texts: list[str], *, query: bool = False) -> list[list[float]]:
    """Call the single permitted AI model. URL and model ID come from event instructions."""
    url = os.getenv("PARAM2_EMBEDDINGS_URL", "").strip()
    key = os.getenv("PARAM2_API_KEY", "").strip()
    if not url or not key:
        raise Param2ConfigurationError(
            "Set PARAM2_API_KEY and PARAM2_EMBEDDINGS_URL from the BharatGen access email."
        )

    dimensions = int(os.getenv("PARAM2_DIMENSIONS", "1024"))
    if dimensions not in (256, 512, 1024, 2048):
        raise Param2ConfigurationError("PARAM2_DIMENSIONS must be 256, 512, 1024 or 2048.")

    payload: dict[str, Any] = {
        "input": texts,
        "dimensions": dimensions,
    }
    model_name = os.getenv("PARAM2_MODEL", "").strip()
    if model_name:
        payload["model"] = model_name
    # BharatGen's published recipe instructs queries and leaves passages unprompted.
    if query:
        payload["instruction"] = "Retrieve text based on user query."

    timeout = float(os.getenv("PARAM2_TIMEOUT_SECONDS", "25"))
    auth_header = os.getenv("PARAM2_API_KEY_HEADER", "Authorization").strip()
    auth_prefix = os.getenv("PARAM2_API_KEY_PREFIX", "Bearer").strip()
    auth_value = f"{auth_prefix} {key}".strip() if auth_prefix else key
    headers = {auth_header: auth_value, "Content-Type": "application/json"}

    try:
        async with httpx.AsyncClient(timeout=timeout) as client:
            response = await client.post(url, json=payload, headers=headers)
            response.raise_for_status()
            body = response.json()
    except httpx.TimeoutException as exc:
        raise Param2APIError("Param 2 request timed out. Please retry.") from exc
    except httpx.HTTPStatusError as exc:
        # Never echo headers or credentials in the error.
        detail = exc.response.text[:240] if exc.response is not None else "HTTP error"
        raise Param2APIError(f"Param 2 returned HTTP {exc.response.status_code}: {detail}") from exc
    except (httpx.HTTPError, ValueError) as exc:
        raise Param2APIError(f"Could not reach or parse the Param 2 endpoint: {exc}") from exc

    rows = body.get("data") if isinstance(body, dict) else None
    if not isinstance(rows, list) or len(rows) != len(texts):
        raise Param2APIError("Unexpected embeddings response: expected one data item per input.")

    rows = sorted(rows, key=lambda item: item.get("index", 0))
    vectors: list[list[float]] = []
    for row in rows:
        vector = row.get("embedding")
        if not isinstance(vector, list) or not vector:
            raise Param2APIError("The embeddings response did not contain a valid vector.")
        vectors.append([float(value) for value in vector])
    return vectors
