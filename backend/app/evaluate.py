"""Small, explicit retrieval evaluation. Labels are illustrative and must be reviewed by humans."""
from __future__ import annotations

import asyncio
import json
from pathlib import Path

from .retrieval import search

CASE_PATH = Path(__file__).resolve().parents[2] / "evaluation" / "test-cases.json"


def load_cases():
    cases = json.loads(CASE_PATH.read_text(encoding="utf-8"))
    if not isinstance(cases, list) or not cases:
        raise ValueError("Evaluation test set must be a non-empty JSON array.")
    for case in cases:
        if not isinstance(case, dict) or not case.get("query") or not case.get("relevant"):
            raise ValueError("Every evaluation case needs a query and relevant record IDs.")
    return cases


async def main():
    cases = load_cases()
    recalls, precisions, reciprocal_ranks = [], [], []
    for case in cases:
        result = await search(case["query"], limit=5)
        if result["mode"] != "param2":
            raise SystemExit("Evaluation stopped: configure the live Param 2 API first. Demo-mode scores are not model metrics.")
        ranked = [item["id"] for item in result["results"]]
        relevant = set(case["relevant"])
        hits = [index for index, item_id in enumerate(ranked, 1) if item_id in relevant]
        recalls.append(len(set(ranked) & relevant) / len(relevant))
        precisions.append(len(set(ranked) & relevant) / 5)
        reciprocal_ranks.append(1 / hits[0] if hits else 0)

    report = {
        "model": "BharatGen Param 2 Embedding",
        "mode": "live Param 2",
        "test_cases": len(cases),
        "languages_tested": sorted({case["language"] for case in cases}),
        "recall_at_5": round(sum(recalls) / len(recalls), 4),
        "precision_at_5": round(sum(precisions) / len(precisions), 4),
        "mrr_at_5": round(sum(reciprocal_ranks) / len(reciprocal_ranks), 4),
        "note": "Starter labels require independent human review; disclose catalogue size and language coverage."
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
