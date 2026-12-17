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
    records = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    if not isinstance(records, list):
        raise ValueError("Opportunity catalogue must be a JSON array.")
    ids = [item.get("id") for item in records if isinstance(item, dict)]
    if len(ids) != len(records) or len(ids) != len(set(ids)):
        raise ValueError("Opportunity catalogue contains invalid or duplicate records.")
    return records


def _norm(vector: list[float]) -> list[float]:
    magnitude = math.sqrt(sum(value * value for value in vector))
    if not math.isfinite(magnitude):
        raise ValueError("Embedding contains non-finite values.")
    if not magnitude:
        return vector
    return [value / magnitude for value in vector]


def _cosine(left: list[float], right: list[float]) -> float:
    if len(left) != len(right):
        raise ValueError("Embedding dimensions do not match.")
    a, b = _norm(left), _norm(right)
    return sum(x * y for x, y in zip(a, b))


def _tokens(value: str) -> set[str]:
    # Demo-only token overlap. This is intentionally not described as multilingual semantics.
    return set(re.findall(r"[\w\u0900-\u097F\u0980-\u09FF\u0B80-\u0BFF\u0C00-\u0C7F]+", value.lower()))


def _demo_score(query: str, record: dict[str, Any]) -> float:
    query_terms = _tokens(query)
    doc_terms = _tokens(" ".join([
        record.get("title", ""), record.get("summary", ""),
        " ".join(record.get("keywords", [])), " ".join(record.get("eligibility", []))
    ]))
    if not query_terms:
        return 0.0
    return len(query_terms & doc_terms) / len(query_terms)


async def search(
    query: str, category: str = "All", education: str = "All", limit: int = 8
) -> dict[str, Any]:
    query = query.strip()
    if len(query) < 2:
        raise ValueError("Enter at least two non-space characters.")
    if not 1 <= limit <= 20:
        raise ValueError("limit must be between 1 and 20.")

    records = load_records()
    selected = [
        item for item in records
        if (category == "All" or item["category"] == category)
        and (education == "All" or education in item.get("education_levels", []))
    ]
    mode = "param2" if param2.configured() else "demo"
    if not selected:
        return {"mode": mode, "results": [], "total": 0, "indexed_records": 0}

    if mode == "param2":
        passages = [
            f'{item["title"]}. {item["summary"]}. {" ".join(item.get("keywords", []))}. '
            f'{" ".join(item.get("eligibility", []))}'
            for item in selected
        ]
        try:
            dimensions = int(os.getenv("PARAM2_DIMENSIONS", "1024"))
        except ValueError as exc:
            raise param2.Param2ConfigurationError("PARAM2_DIMENSIONS must be an integer.") from exc
        cache_key = (dimensions, tuple(passages))
        doc_vectors = _DOC_VECTOR_CACHE.get(cache_key)
        query_vectors = await param2.embed([query], query=True)
        if len(query_vectors) != 1:
            raise param2.Param2APIError("Param 2 did not return exactly one query vector.")
        if doc_vectors is None:
            doc_vectors = await param2.embed(passages, query=False)
            if len(doc_vectors) != len(selected):
                raise param2.Param2APIError("Param 2 returned an unexpected document-vector count.")
            _DOC_VECTOR_CACHE.clear()
            _DOC_VECTOR_CACHE[cache_key] = doc_vectors
        if len(doc_vectors) != len(selected):
            _DOC_VECTOR_CACHE.pop(cache_key, None)
            raise param2.Param2APIError("Cached catalogue vectors do not match the active catalogue.")
        scored = [(item, _cosine(query_vectors[0], vector)) for item, vector in zip(selected, doc_vectors)]
    else:
        scored = [(item, _demo_score(query, item)) for item in selected]

    scored.sort(key=lambda pair: pair[1], reverse=True)
    threshold = 0.18 if mode == "param2" else 0.08
    results = []
    for item, score in scored:
        if len(results) >= limit:
            break
        if score < threshold:
            continue
        results.append({
            **item,
            "score": round(float(score), 4),
            "match_label": ("Strong semantic match" if score >= 0.55 else "Relevant match" if score >= 0.32 else "Possible match") if mode == "param2" else "Sample keyword match",
            "why_matched": "Ranked by cross-language semantic similarity." if mode == "param2" else "Sample-mode keyword overlap; connect the event API for semantic retrieval."
        })
    return {
        "mode": mode, "results": results, "total": len(results),
        "indexed_records": len(selected), "ranking": "cosine_similarity" if mode == "param2" else "lexical_overlap"
    }
