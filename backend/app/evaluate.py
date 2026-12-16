"""Small, explicit retrieval evaluation. Labels are illustrative and must be reviewed by humans."""
from __future__ import annotations

import asyncio
import json
from pathlib import Path

from .retrieval import search

# Human-review these relevance labels before using the numbers in a submission.
CASES = [
    {"language":"English","query":"I need money help for my college studies", "relevant":["nsp","csss","nsp-post-matric"]},
    {"language":"Hindi","query":"मुझे कॉलेज की पढ़ाई के लिए छात्रवृत्ति चाहिए", "relevant":["nsp","csss","nsp-post-matric"]},
    {"language":"Tamil","query":"பெண்கள் பொறியியல் படிப்புக்கான உதவித்தொகை", "relevant":["aicte-pragati"]},
    {"language":"Telugu","query":"నాకు ఉద్యోగం కావాలి, కెరీర్ మార్గదర్శకం కావాలి", "relevant":["ncs"]},
    {"language":"Bengali","query":"দক্ষতা প্রশিক্ষণ ও সার্টিফিকেট কোর্স খুঁজছি", "relevant":["skill-india"]},
    {"language":"Marathi","query":"मला विज्ञान पदवीसाठी शिष्यवृत्ती हवी आहे", "relevant":["inspire-she","nsp","csss"]},
    {"language":"Gujarati","query":"મને સરકારની સ્પર્ધા અથવા ક્વિઝમાં ભાગ લેવો છે", "relevant":["mygov"]}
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
        "test_cases": len(CASES),
        "languages_tested": sorted({case["language"] for case in CASES}),\n        "languages_tested": sorted({case["language"] for case in CASES}),
        "recall_at_5": round(sum(recalls) / len(recalls), 4),
        "precision_at_5": round(sum(precisions) / len(precisions), 4),
        "mrr_at_5": round(sum(reciprocal_ranks) / len(reciprocal_ranks), 4),
        "note": "Starter labels require human review; disclose catalogue size and language coverage."
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
