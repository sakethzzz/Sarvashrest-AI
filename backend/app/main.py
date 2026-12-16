from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, field_validator

load_dotenv(Path(__file__).resolve().parents[1] / ".env")

from . import param2
from .param2 import Param2APIError, Param2ConfigurationError
from .retrieval import load_records, search

app = FastAPI(
    title="SARVASHREST AI API",
    description="Multilingual semantic opportunity discovery powered only by BharatGen Param 2 Embedding.",
    version="1.1.0",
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
    language: str = Field(default="Auto-detect", max_length=40)
    limit: int = Field(default=8, ge=1, le=20)

    @field_validator("query")
    @classmethod
    def query_must_contain_text(cls, value: str) -> str:
        if len(value.strip()) < 2:
            raise ValueError("Enter at least two non-space characters.")
        return value.strip()


@app.get("/api/health")
async def health():
    live_configured = param2.configured()
    return {
        "status": "ok",
        "product": "SARVASHREST AI",
        "model": "Param 2 Embedding",
        "mode": "param2" if live_configured else "demo",
        "model_configured": live_configured,
        "catalogue_records": len(load_records()),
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
        result = await search(payload.query, payload.category, payload.education, payload.limit)
        # The chosen language is diagnostic metadata only. We do not translate or rewrite
        # user text: Param 2 receives the original script and wording unchanged.
        result["query_language"] = payload.language
        return result
    except (Param2APIError, Param2ConfigurationError) as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Search failed safely. Please try again.") from exc


# Container deployment serves UI + API from one origin. Local Vite uses its /api proxy.
static_dir = Path(__file__).resolve().parent / "static"
if static_dir.is_dir() and (static_dir / "index.html").is_file():
    app.mount("/", StaticFiles(directory=static_dir, html=True), name="frontend")
else:
    @app.get("/")
    async def root():
        return {"message": "SARVASHREST AI API", "docs": "/docs", "health": "/api/health"}
