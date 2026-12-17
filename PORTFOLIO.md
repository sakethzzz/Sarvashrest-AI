# SARVASHREST AI — Portfolio Summary

## Project
**SARVASHREST AI — Multilingual Opportunity Discovery**

A full-stack semantic search prototype that helps Indian students and job seekers discover public opportunities by expressing their needs in their preferred language.

## Resume-ready description
Designed and built a multilingual opportunity-discovery platform using React, FastAPI and BharatGen Param 2 Embedding. Implemented original-script query embedding, cosine-similarity retrieval, configurable inference integration, metadata filtering, source-linked results, and an explicit lexical fallback when the model endpoint is unavailable. Added a responsive animated interface, persistent theme switching, saved opportunities, API health/catalogue endpoints, automated tests and CI.

## Technical highlights
- **Frontend:** React, Vite, Framer Motion, Lucide, responsive CSS, local persistence.
- **Backend:** Python, FastAPI, Pydantic, HTTPX.
- **AI retrieval:** BharatGen Param 2 Embedding via an OpenAI-compatible `/v1/embeddings` contract.
- **Ranking:** L2-normalized cosine similarity; deterministic category and education filters.
- **Reliability:** input validation, dimension checks, finite-vector checks, timeout handling, generic API errors, warm-process document-vector cache.
- **Quality:** automated backend tests, frontend production build, Docker build workflow, and a labelled evaluation starter set.

## Honest project status
- Public web app deployed on Vercel.
- Landing page, discovery flow, search rendering, saved list, themes and official source links verified in a browser.
- Production API health and catalogue endpoints verified.
- The currently verified public deployment reports SAMPLE MODE because the team-specific event embeddings endpoint is not configured in deployment.
- Live Param 2 semantic retrieval is implemented in code but must be validated with the team's actual event endpoint before claiming it as a live production result.
- The current catalogue contains 13 curated public opportunity records; it is a starter set, not a complete national index.
- Evaluation currently contains seven starter cases across seven languages; labels require independent review and no application accuracy score is claimed.

## Demonstration
- Live app: https://sarvashrest-ai.vercel.app
- GitHub: https://github.com/sakethzzz/Sarvashrest-AI
- API health: https://sarvashrest-ai.vercel.app/api/health
- API catalogue: https://sarvashrest-ai.vercel.app/api/catalogue

## Suggested resume bullets
1. Built a full-stack multilingual opportunity discovery platform with React and FastAPI, supporting native-script search across 22 Indian languages and English through Param 2 Embedding integration.
2. Implemented embedding-based retrieval using normalized cosine similarity, configurable inference API authentication, deterministic metadata filters and transparent sample-mode fallback.
3. Shipped a responsive animated web application with saved opportunities, theme persistence, source attribution, API health checks, Docker support and automated CI.

Use the first bullet as an architecture claim, but describe the Param 2 endpoint as implemented/configurable until a live event-endpoint query has been verified.
