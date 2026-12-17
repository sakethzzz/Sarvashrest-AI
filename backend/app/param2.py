"""Thin, auditable client for the event-provided Param 2 embeddings endpoint."""
from __future__ import annotations

import math
import os
from typing import Any
from urllib.parse import urlparse

import httpx


class Param2ConfigurationError(RuntimeError):
    pass


class Param2APIError(RuntimeError):
    pass


def configured() -> bool:
    key = (os.getenv("PARAM2_API_KEY_V2", "") or os.getenv("PARAM2_API_KEY", "")).strip()
    return bool(key and os.getenv("PARAM2_EMBEDDINGS_URL", "").strip())


def _positive_float(name: str, default: str) -> float:
    try:
        value = float(os.getenv(name, default))
    except (TypeError, ValueError) as exc:
        raise Param2ConfigurationError(f"{name} must be a positive number.") from exc
    if not math.isfinite(value) or value <= 0:
        raise Param2ConfigurationError(f"{name} must be a positive number.")
    return value


async def embed(texts: list[str], *, query: bool = False) -> list[list[float]]:
    """Call the single permitted AI model. URL and model ID come from event instructions."""
    url = os.getenv("PARAM2_EMBEDDINGS_URL", "").strip()
    key = (os.getenv("PARAM2_API_KEY_V2", "") or os.getenv("PARAM2_API_KEY", "")).strip()
    if not url or not key:
        raise Param2ConfigurationError(
            "Set PARAM2_API_KEY and PARAM2_EMBEDDINGS_URL from the BharatGen access email."
        )
    parsed_url = urlparse(url)
    if parsed_url.scheme not in {"https", "http"} or not parsed_url.netloc:
        raise Param2ConfigurationError("PARAM2_EMBEDDINGS_URL must be a valid HTTP(S) URL.")
    if not texts or any(not isinstance(value, str) or not value.strip() for value in texts):
        raise Param2ConfigurationError("Embedding input must contain non-empty text strings.")

    try:
        dimensions = int(os.getenv("PARAM2_DIMENSIONS", "1024"))
    except ValueError as exc:
        raise Param2ConfigurationError("PARAM2_DIMENSIONS must be an integer.") from exc
    if dimensions not in (256, 512, 1024, 2048):
        raise Param2ConfigurationError("PARAM2_DIMENSIONS must be 256, 512, 1024 or 2048.")

    payload: dict[str, Any] = {"input": texts, "dimensions": dimensions}
    model_name = os.getenv("PARAM2_MODEL", "").strip()
    if model_name:
        payload["model"] = model_name
    # Query instruction is applied only to the query; catalogue passages remain unprompted.
    if query:
        payload["instruction"] = "Retrieve text based on user query."

    timeout = _positive_float("PARAM2_TIMEOUT_SECONDS", "25")
    auth_header = os.getenv("PARAM2_API_KEY_HEADER", "Authorization").strip()
    if not auth_header:
        raise Param2ConfigurationError("PARAM2_API_KEY_HEADER cannot be empty.")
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
        status = exc.response.status_code if exc.response is not None else "unknown"
        # Do not echo response bodies: gateways can include request metadata in errors.
        raise Param2APIError(f"Param 2 returned HTTP {status}. Check endpoint and authentication settings.") from exc
    except (httpx.HTTPError, ValueError) as exc:
        raise Param2APIError(f"Could not reach or parse the Param 2 endpoint ({type(exc).__name__}).") from exc

    rows = body.get("data") if isinstance(body, dict) else None
    if not isinstance(rows, list) or len(rows) != len(texts):
        raise Param2APIError("Unexpected embeddings response: expected one data item per input.")
    try:
        indexed_rows = []
        for position, row in enumerate(rows):
            if not isinstance(row, dict):
                raise ValueError("invalid row")
            index = row.get("index", position)
            if not isinstance(index, int) or index < 0:
                raise ValueError("invalid index")
            indexed_rows.append((index, row))
        indexed_rows.sort(key=lambda pair: pair[0])
        if [index for index, _ in indexed_rows] != list(range(len(texts))):
            raise ValueError("missing or duplicate index")
        vectors: list[list[float]] = []
        for _, row in indexed_rows:
            raw = row.get("embedding")
            if not isinstance(raw, list) or len(raw) != dimensions:
                raise ValueError("invalid vector dimensions")
            vector = [float(value) for value in raw]
            if not all(math.isfinite(value) for value in vector):
                raise ValueError("non-finite vector value")
            vectors.append(vector)
    except (TypeError, ValueError, OverflowError) as exc:
        raise Param2APIError(f"Invalid embeddings response ({str(exc) or 'malformed vector'}).") from exc
    return vectors
