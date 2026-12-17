# SARVASHREST AI — Submission Brief

## One-line pitch
SARVASHREST AI helps people discover Indian public opportunities in the language they are comfortable using, using cross-language semantic retrieval powered by BharatGen Param 2 Embedding.

## Problem
Scholarships, career services, skill programmes and public participation opportunities are spread across separate portals. People often need to know the exact English keywords before they can find relevant information, even when they understand the opportunity in another Indian language.

## Solution
A source-first discovery interface where a user writes a natural-language need in a supported language. The backend embeds the original query with Param 2, compares it with catalogue passage embeddings, ranks by cosine similarity, applies deterministic metadata filters, and returns the original listing with its official source.

## Who it serves
- Students searching for scholarships and education support.
- Job seekers exploring career and employment services.
- Learners looking for skill-development and certification programmes.
- Citizens looking for public competitions and participation opportunities.

## Example user journey
1. A student enters a Hindi query asking for financial support for undergraduate studies.
2. The backend sends the original Hindi query to Param 2 with the retrieval instruction.
3. Catalogue entries are embedded without the query instruction.
4. Cosine similarity ranks the entries; category and education filters narrow the set.
5. The user sees the result, eligibility caveats, and official source link.
6. The user can save a listing locally and verify current rules at the source.

## Technical contribution
- Original-script cross-lingual embeddings rather than translation-first search.
- Semantic similarity ranking with explicit dimension validation and finite-vector checks.
- Deterministic metadata filtering.
- Cache of document vectors within a warm backend process.
- Honest SAMPLE MODE when the event endpoint is unavailable.
- Evaluation script that refuses to mislabel lexical demo scores as model scores.

## Model-use declaration
Only BharatGen Param 2 Embedding is called by the product, through the configured `/v1/embeddings` endpoint. No generative LLM, other embedding model, translation model, or learned reranker is used. AI coding tools were used for development only; they are not part of the running product.

## Current scope and honest limitations
- The committed catalogue is a small starter catalogue, not a complete national opportunity database.
- The current evaluation set has seven illustrative labelled queries across seven languages; labels require human review.
- Language selection is provided in the interface; original text is sent to the embedding model.
- Model coverage is 22 scheduled Indian languages plus English, but application-level accuracy must be measured per language and is not assumed equal.
- The live semantic mode requires the team-specific event endpoint and key. Without the endpoint, the interface clearly labels its lexical fallback as SAMPLE MODE.
- Deadlines and eligibility must be checked on official sources.

## Next steps
1. Validate the event endpoint with a real query and record the result.
2. Expand and human-label a multilingual benchmark across all 23 languages.
3. Grow the catalogue from verified official sources with freshness monitoring.
4. Persist saved items and user profiles only with clear consent.
5. Add more robust hybrid lexical/semantic retrieval and a reproducible benchmark report, without adding another AI model.
