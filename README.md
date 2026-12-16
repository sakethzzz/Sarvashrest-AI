# SARVASHREST AI

**One India. Many Languages. One Understanding.**

SARVASHREST AI is a multilingual semantic discovery platform built for BharatGen Embeddathon 2026. It uses **BharatGen Param 2 Embedding as its only AI model** to retrieve relevant public opportunities across Indian languages.

> The product is an information-discovery and retrieval system, not an AI chatbot. It does not generate answers with an LLM.

## What it does

- Search for scholarships, education support and public opportunities using natural-language queries.
- Retrieve relevant records across languages using Param 2 embeddings.
- Apply transparent, deterministic filters for category, education level and other structured fields.
- Show source links, eligibility notes, update metadata and match explanations.
- Provide an honest no-good-match state rather than inventing an answer.
- Offer an evaluation view with retrieval metrics on a labelled test set.

## Product experience

A warm, minimal interface with a peach/terracotta/cream palette, responsive layouts, subtle motion, refined hover states and a persistent light/dark theme. Motion is progressive enhancement; search remains usable if animation is disabled.

## Architecture

```
React + Vite
    |
    | /api/search
    v
FastAPI backend
    |
    +--> Param 2 Embedding API (query + document vectors)
    |
    +--> cosine similarity + deterministic metadata filters
    |
    +--> curated opportunity records with source URLs
    |
    v
ranked results + evidence + retrieval diagnostics
```

**Only model call:** Param 2 Embedding `/v1/embeddings` (configured by `PARAM2_EMBEDDINGS_URL`). No LLM, external embedding model or learned reranker is used.

## Run locally

### Requirements
- Node.js 18+
- Python 3.10+

### Backend

```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env  # Windows
# cp .env.example .env  # macOS/Linux
uvicorn app.main:app --reload --port 8000
```

Set the event credentials in `backend/.env`:

```env
PARAM2_API_KEY=your_event_key
PARAM2_EMBEDDINGS_URL=https://YOUR-EVENT-ENDPOINT/v1/embeddings
PARAM2_MODEL=  # only if the event gateway requires a model field
PARAM2_DIMENSIONS=1024
```

Use the exact endpoint, model identifier and authentication header specified in the BharatGen access email. The URL above is a placeholder, not a live endpoint. The key must never be committed.

If no endpoint/key is configured, the backend exposes a clearly labelled **DEMO MODE** using deterministic lexical matching so the interface can be explored. Demo-mode results are not Param 2 results and must not be presented as model evaluation.

### Run both services with Docker

Copy `backend/.env.example` to `backend/.env`, enter the event endpoint and key, then run from the repository root:

```bash
docker compose up --build
```

Open `http://localhost:5173`. The API health check is at `http://localhost:8000/api/health`. If Docker is unavailable, use the manual steps below.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Vite proxies `/api` to `http://localhost:8000`. Open the local URL printed by Vite.

## Deploy a shareable prototype

The repository includes a Render Blueprint for a **single-service deployment**: the Docker build compiles the React UI, then FastAPI serves both the UI and API from the same origin. This avoids a separate frontend/backend CORS setup.

1. Open [Render Blueprint](https://render.com/deploy) and connect this GitHub repository.
2. Render detects `render.yaml` and creates the `sarvashrest-ai` web service.
3. Add the event endpoint and private key in the service's Environment settings when available. Keep both as secret environment variables; never add them to GitHub.
4. Deploy. The public URL serves the app; append `/api/health` to check whether it is in sample or live Param 2 mode.

The free web service may spin down when idle. Until the BharatGen endpoint and key are configured, the UI deliberately displays **SAMPLE MODE** and uses only local lexical matching. A live Param 2 search is not claimed until the event API is configured and tested.

## Environment variables

| Variable | Purpose |
|---|---|
| `PARAM2_API_KEY` | Private event API key |
| `PARAM2_EMBEDDINGS_URL` | Exact event embeddings endpoint |
| `PARAM2_MODEL` | Optional model identifier; set only if required by the event gateway |
| `PARAM2_DIMENSIONS` | 256, 512, 1024 or 2048 |
| `PARAM2_TIMEOUT_SECONDS` | Request timeout |
| `PARAM2_API_KEY_HEADER` | Auth header name (default `Authorization`) |
| `PARAM2_API_KEY_PREFIX` | Auth prefix (default `Bearer`; blank for a raw API-key header) |
| `CORS_ORIGINS` | Allowed frontend origins |

## Evaluation

The evaluation script measures Recall@5, Precision@5 and MRR on a small, human-labelled multilingual query set. Run it only with the Param 2 API configured:

```bash
cd backend
python -m app.evaluate
```

Report the dataset size, language coverage, relevance-labeling method and whether results came from live Param 2 or demo mode. Do not claim benchmark scores that have not been measured.

## Data and limitations

The included opportunity records are a small starter catalogue with official source links. They are not a complete or automatically updated government database. Always verify deadlines and eligibility on the linked official source before applying. More records can be added to `backend/data/opportunities.json`.

Language coverage follows the model's published scope: 22 scheduled Indian languages and English. Do not claim equal performance in every language; the model documentation notes weaker performance for Manipuri.

## Competition compliance

- Param 2 Embedding is the only AI model called by the product.
- Ranking uses vector similarity and transparent deterministic rules.
- No generative chatbot, external embedding model or learned reranker.
- Every model call is documented above.
- API credentials are supplied through environment variables only.
- Open-source libraries and public data are credited in their respective sources.

## Repository structure

```
backend/
  app/
    main.py
    param2.py
    retrieval.py
    evaluate.py
    data/opportunities.json
  .env.example
  Dockerfile
  requirements.txt
  tests/test_retrieval.py
frontend/
  src/
    App.jsx
    main.jsx
    index.css
  index.html
  package.json
  vite.config.js
  Dockerfile
docker-compose.yml
```

## License

MIT for the original project code. Third-party data and dependencies retain their own licences and terms.
