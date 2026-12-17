# Evaluation protocol

## Current starter evaluation
`backend/app/evaluate.py` contains seven illustrative query cases in English, Hindi, Tamil, Telugu, Bengali, Marathi and Gujarati. Each case has a human-review-required list of relevant catalogue IDs.

The script reports Recall@5, Precision@5 and MRR@5 only when the live Param 2 endpoint is configured. It exits rather than reporting lexical demo scores as model performance.

## Definitions
- **Recall@5:** relevant retrieved records in the top five divided by all labelled relevant records for that query.
- **Precision@5:** relevant retrieved records in the top five divided by five. If fewer than five records are returned, unfilled positions count as non-relevant.
- **MRR@5:** reciprocal rank of the first relevant result, or zero if none appears in the top five.

## Reproducibility checklist
Before publishing a score, record:
1. Git commit SHA.
2. Model identifier and embedding dimensions.
3. Endpoint version/date (never publish the API key or private URL).
4. Catalogue snapshot and record count.
5. Query set, language, and human relevance labels.
6. Number and identity of reviewers; adjudication approach.
7. Whether the run used live Param 2 or sample mode.
8. Search filters and top-k setting.

## Required next benchmark expansion
Build a reviewed set covering all 23 supported languages, same-language and cross-language query/document pairs, code-mixing, transliteration, exact entity names, and constrained queries. Include multiple queries per language and a held-out test split. Report per-language metrics and macro averages; do not infer equal quality from model language coverage.

## Limitations
The current seven-case set is a smoke-test starter, not a statistically representative benchmark. Its labels are illustrative and must be independently checked against the actual catalogue. No performance number is published in this repository until a live run is completed and the labels are reviewed.
