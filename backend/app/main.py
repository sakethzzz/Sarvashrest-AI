from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

load_dotenv(Path(__file__).resolve().parents[1] / ".env")

from . import param2
from .param2 import Param2APIError, Param2ConfigurationError
from .retrieval import load_records, search

app = FastAPI(
    title="SARVASHREST AI API",
    description="Multilingual semantic opportunity discovery powered only by BharatGen Param 2 Embedding.",
    version="1.0.0",
)

origins = [value.strip() for value in os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",") if value.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


class SearchRequest(BaseModel):
    query: str = Field(min_length=2, max_length=1500)
    category: str = "All"
    education: str = "All"
    limit: int = Field(default=8, ge=1, le=20)


@app.get("/api/health")
async def health():
    return {
        "status": "ok",
        "product": "SARVASHREST AI",
        "model": "Param 2 Embedding",
        "mode": "param2" if param2.configured() else "demo",
        "model_configured": param2.configured(),
    }


@app.get("/api/catalogue")
async def catalogue():
    records = load_records()
    return {
        "count": len(records),
        "categories": sorted({item["category"] for item in records}),
        "records": records,
    }


@app.post("/api/search")
async def search_endpoint(payload: SearchRequest):
    try:
        return await search(payload.query.strip(), payload.category, payload.education, payload.limit)
    except (Param2APIError, Param2ConfigurationError) as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Search failed safely. Please try again.") from exc


# In the container deployment, FastAPI serves the built React app and API from
# one origin. Local Vite development continues to use its /api proxy.
static_dir = Path(__file__).resolve().parent / "static"
if static_dir.is_dir() and (static_dir / "index.html").is_file():
    app.mount("/", StaticFiles(directory=static_dir, html=True), name="frontend")
else:
    @app.get("/")
    async def root():
        return {"message": "SARVASHREST AI API", "docs": "/docs", "health": "/api/health"}
