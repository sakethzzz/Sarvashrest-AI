# SARVASHREST AI
**One India. Many Languages. One Understanding.**

> Ask in your language. Discover opportunities by meaning.

SARVASHREST AI is a multilingual opportunity-discovery prototype for students and job seekers in India. A person can express an information need in one of 22 scheduled Indian languages or English and retrieve relevant catalogue entries, even when the catalogue text is written in another language.

It is built for the **BharatGen Embeddathon 2026**. The product uses **BharatGen Param 2 Embedding as its only AI model**. It is a retrieval product, not a generative chatbot.

## Why it matters
Opportunity information is scattered across government portals and institutions. Search is often English-first and keyword-dependent. SARVASHREST aims to reduce that language and discovery barrier with meaning-based retrieval and direct source links.

## What works in this repository
- Responsive React interface with animated landing story and discovery workspace.
- 23-language selector (22 scheduled Indian languages + English), native-script query input, and original-query submission.
- Param 2 embedding client using the event-compatible OpenAI-style `/v1/embeddings` contract, query instruction, configurable dimensions and authentication header.
- Cosine-similarity semantic ranking when the event endpoint is configured.
- Clearly labelled lexical SAMPLE MODE when credentials/endpoint are absent; sample results are never reported as Param 2 evaluation.
- Category and education-level filters, saved opportunities (browser-local), source links, empty/error/loading states, and persistent light/dark theme.
- FastAPI health and catalogue endpoints.
- Unit tests and a small starter evaluation set.

## Screens and experience
1. **Landing:** product story, language-orbit visual, and how-it-works sections.
2. **Discover:** natural-language query, language selector, category and education filters, ranked result cards.
3. **Saved:** browser-local shortlist.
4. **Trust cues:** explicit sample/live status, official source links, and eligibility disclaimers.

## Architecture
```
React + Vite + Framer Motion
        |
        | /api/search
        v
FastAPI
        |
        +---- Param 2 Embedding /v1/embeddings
        |       query instruction: "Retrieve text based on user query."
        |       documents: no query instruction
        |
        +---- L2-normalized cosine similarity
        |
        +---- deterministic category / education filters
        |
        v
Ranked catalogue entries + source evidence
```

**Model-call disclosure:** the only model call made by the application is to BharatGen Param 2 Embedding at the configured `PARAM2_EMBEDDINGS_URL`. No LLM, translation model, external embedding model, generative chatbot, or learned reranker is used. Query text is passed in its original script. The application does not translate every query into English.

## Param 2 setup

The event access email contains the team-specific API key and the endpoint/authentication details. The endpoint is not guessed or hard-coded because the event gateway URL and auth contract must match the instructions sent to the team.

1. Copy `backend/.env.example` to `backend/.env`.
2. Fill in the exact endpoint and credentials from the event access email.
3. Keep `.env` private; never commit the key.
4. Run the backend and frontend, or configure the same variables as encrypted deployment secrets.

Example variable names (values intentionally omitted):

```env
PARAM2_API_KEY=
PARAM2_API_KEY_V2=
PARAM2_EMBEDDINGS_URL=
PARAM2_MODEL=
PARAM2_DIMENSIONS=1024
PARAM2_TIMEOUT_SECONDS=25
PARAM2_API_KEY_HEADER=Authorization
PARAM2_API_KEY_PREFIX=Bearer
```

The code accepts `PARAM2_API_KEY_V2` first and falls back to `PARAM2_API_KEY`. Set `PARAM2_MODEL` only if the event gateway requires it. Supported dimensions: 256, 512, 1024 or 2048. Use the same dimensions for query and document vectors.

### Important deployment note
The 1.4B model is not loaded inside Vercel. The app calls the event-hosted inference endpoint. If the team endpoint is not configured, the app remains in SAMPLE MODE. A local self-hosted option is possible using BharatGen's published vLLM container and a compatible GPU (the model page describes at least 8 GB free GPU memory); it is not a realistic free Vercel serverless workload.

## Run locally

### Backend
```bash
cd backend
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

### Frontend
In a second terminal:
```bash
cd frontend
npm install
npm run dev
```
Open the Vite URL (normally `http://localhost:5173`). Vite proxies `/api` to FastAPI.

### Docker
From the repository root:
```bash
cp backend/.env.example backend/.env
docker compose up --build
```
Open `http://localhost:5173`. API health: `http://localhost:8000/api/health`.

## API
- `GET /api/health` — service state, model mode, catalogue count.
- `GET /api/catalogue` — catalogue records and categories.
- `POST /api/search` — accepts `query`, `category`, `education`, `language`, and `limit`.

Example request:
```json
{"query":"मुझे कॉलेज की पढ़ाई के लिए छात्रवृत्ति चाहिए","category":"All","education":"Undergraduate","language":"हिन्दी","limit":8}
```

The `language` field is interface/diagnostic metadata; the original query is what is embedded. The model itself performs cross-language representation.

## Evaluation
- Run backend checks: `cd backend && python -m unittest discover -s tests -v`.
- Run the live evaluation only after configuring the event endpoint: `cd backend && python -m app.evaluate`.
- The starter set currently contains seven illustrative cases across English, Hindi, Tamil, Telugu, Bengali, Marathi and Gujarati. Relevance labels must be reviewed by humans before publishing metrics.
- The evaluation script refuses to report model metrics in SAMPLE MODE.
- See [evaluation/README.md](evaluation/README.md) for methodology and limitations.

Do not claim 23-language application accuracy from model language coverage alone. Report the exact test set, catalogue size, labels, live/demo mode, and measured results.

## Data quality and limitations
The committed catalogue is a small, curated starter set of public opportunity directories/programmes. It is not a complete or automatically refreshed national database. Many entries represent portals containing multiple schemes, not one guaranteed award. Eligibility, dates, amounts and availability vary; verify the current official notification before applying. No listing should be described as personally eligible without checking the scheme's current rules.

## Security
- Never commit `.env`, API keys, tokens, or private event credentials.
- Use encrypted environment variables on deployment.
- Do not place credentials in frontend variables (e.g. `VITE_*`).
- The app returns generic API errors and does not echo gateway response bodies.

## Competition compliance
- Param 2 Embedding is the only AI model called by the product.
- No LLM, external embedding model, translation model, or reranker is used.
- Every model call is disclosed above.
- Open-source dependencies are listed in `frontend/package.json` and backend requirements.
- Public-source records link to their originating websites.

## Repository map
```
backend/
  app/
    main.py
    param2.py
    retrieval.py
    evaluate.py
    data/opportunities.json
  tests/test_retrieval.py
  .env.example
  Dockerfile
frontend/
  src/App.jsx
  src/index.css
  src/main.jsx
  api/[...path].py
evaluation/
  README.md
  test-cases.json
README.md
SUBMISSION_BRIEF.md
```

## Official references
- [BharatGen Embeddathon 2026 — rules, judging and submission checklist](https://bharatgen.com/events/embeddathon/)
- [Param 2 Embedding model and serving instructions](https://bharatgen.com/models/text/param-2-embedding/)
- [Param2-Embedding-1.4B model card](https://huggingface.co/bharatgenai/Param2-Embedding-1.4B)

## License
Original project code: MIT. Third-party data and dependencies retain their own licences and terms.
