"""Small, explicit retrieval evaluation. Labels are illustrative and must be reviewed by humans."""
from __future__ import annotations

import asyncio
import json
from pathlib import Path

from .retrieval import search

# Human-review these relevance labels before using the numbers in a submission.
CASES = [
    {"query":"I need money help for my college studies", "relevant":["nsp","csss","nsp-post-matric"]},
    {"query":"engineering scholarship for girls", "relevant":["aicte-pragati"]},
    {"query":"scholarship for science degree students", "relevant":["inspire-she","nsp","csss"]},
    {"query":"I am looking for a job and career guidance", "relevant":["ncs"]},
    {"query":"free skill training and certification", "relevant":["skill-india"]},
    {"query":"government quiz or competition to participate in", "relevant":["mygov"]}
]


async def main():
    recalls, precisions, reciprocal_ranks = [], [], []
    for case in CASES:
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
        "test_cases": len(CASES),\n        "languages_tested": sorted({case["language"] for case in CASES}),
        "recall_at_5": round(sum(recalls) / len(recalls), 4),
        "precision_at_5": round(sum(precisions) / len(precisions), 4),
        "mrr_at_5": round(sum(reciprocal_ranks) / len(reciprocal_ranks), 4),
        "note": "Starter labels require human review; disclose catalogue size and language coverage."
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
