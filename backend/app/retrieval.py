"""Semantic retrieval and explicitly labelled lexical demo fallback."""
from __future__ import annotations

import json
import math
import os
import re
from pathlib import Path
from typing import Any

from . import param2

DATA_PATH = Path(__file__).parent / "data" / "opportunities.json"
_DOC_VECTOR_CACHE: dict[tuple[int, tuple[str, ...]], list[list[float]]] = {}


def load_records() -> list[dict[str, Any]]:
    return json.loads(DATA_PATH.read_text(encoding="utf-8"))


def _norm(vector: list[float]) -> list[float]:
    magnitude = math.sqrt(sum(value * value for value in vector))
    if not magnitude:
        return vector
    return [value / magnitude for value in vector]


def _cosine(left: list[float], right: list[float]) -> float:
    if len(left) != len(right):
        raise ValueError("Embedding dimensions do not match.")
    a, b = _norm(left), _norm(right)
    return sum(x * y for x, y in zip(a, b))


def _tokens(value: str) -> set[str]:
    return set(re.findall(r"[\w\u0900-\u097F\u0980-\u09FF\u0B80-\u0BFF\u0C00-\u0C7F]+", value.lower()))


def _demo_score(query: str, record: dict[str, Any]) -> float:
    query_terms = _tokens(query)
    doc_terms = _tokens(" ".join([
        record.get("title", ""), record.get("summary", ""),
        " ".join(record.get("keywords", [])), " ".join(record.get("eligibility", []))
    ]))
    if not query_terms:
        return 0.0
    overlap = len(query_terms & doc_terms)
    return overlap / max(1, len(query_terms))


async def search(query: str, category: str = "All", education: str = "All", limit: int = 8) -> dict[str, Any]:
    records = load_records()
    selected = [
        item for item in records
        if (category == "All" or item["category"] == category)
        and (education == "All" or education in item.get("education_levels", []))
    ]
    if not selected:
        return {"mode": "demo" if not param2.configured() else "param2", "results": [], "total": 0}

    if param2.configured():
        passages = [f'{item["title"]}. {item["summary"]}. {" ".join(item.get("keywords", []))}' for item in selected]
        vectors = await param2.embed([query], query=True)
        cache_key = (int(os.getenv("PARAM2_DIMENSIONS", "1024")), tuple(item["id"] for item in selected))
        doc_vectors = _DOC_VECTOR_CACHE.get(cache_key)
        if doc_vectors is None:
            doc_vectors = await param2.embed(passages, query=False)
            _DOC_VECTOR_CACHE.clear()  # retain one active catalogue/configuration in memory
            _DOC_VECTOR_CACHE[cache_key] = doc_vectors
        scored = [(item, _cosine(vectors[0], vector)) for item, vector in zip(selected, doc_vectors)]
        mode = "param2"
    else:
        scored = [(item, _demo_score(query, item)) for item in selected]
        mode = "demo"

    scored.sort(key=lambda pair: pair[1], reverse=True)
    # Similarity threshold is deliberately configurable in code and conservative.
    threshold = 0.18 if mode == "param2" else 0.08
    results = []
    for item, score in scored[:limit]:
        if score < threshold:
            continue
        results.append({
            **item,
            "score": round(float(score), 4),
            "match_label": "Strong semantic match" if score >= 0.55 else "Relevant match" if score >= 0.32 else "Possible match",
            "why_matched": "Ranked by cross-language semantic similarity." if mode == "param2" else "Sample-mode keyword overlap; connect the event API for semantic retrieval."
        })
    return {"mode": mode, "results": results, "total": len(results), "indexed_records": len(selected)}
