# RAGForge

Production-style Retrieval Augmented Generation (RAG) platform for querying unstructured organizational knowledge. Built for a fictional company **NexusCore Technologies** (product: PulseWatch, tools: Mercury, Aegis, Forge, Helios).

Ingests multi-format documents (PDF, DOCX, MD, TXT), builds a vector searchable knowledge base, and provides source-grounded answers via LLM.

## Quick Start

```bash
# 1. Environment
python3 -m venv rag_env
source rag_env/bin/activate
pip install -r requirements.txt

# 2. Set your OpenRouter API key
cp .env.example .env
# edit .env — set OPENROUTER_API_KEY

# 3. Start the API (in-memory mode, zero deps)
JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64 rag_env/bin/uvicorn api.main:app
```

Open http://localhost:8000 in your browser and ask a question.

## Architecture

```
Documents (PDF, DOCX, MD, TXT)
  │
  ▼  src/ingest_documents.py (PySpark)
data/processed/documents.parquet       175 rows
  │
  ▼  src/chunk_documents.py
data/processed/chunks.parquet          342 chunks (250-word windows, 50 overlap)
  │
  ▼  src/generate_embeddings.py (all-MiniLM-L6-v2, 384-dim)
data/curated/embeddings.parquet        342 embeddings
  │
  ▼  src/qdrant_factory.py
Qdrant Vector Database                 Collection: rag_forge
  │
  ▼  src/retrieve_chunks.py (semantic search, top-5)
  │
  ▼  src/answer_question.py (OpenRouter → deepseek/deepseek-v4-flash)
  │
FastAPI API (api/main.py)
  ├── GET  /          → Jinja2 + HTMX chat UI
  ├── POST /ask       → HTML fragment (HTMX swap)
  └── POST /api/ask   → JSON (curl / external consumers)
```

## Qdrant Modes

RAGForge supports two Qdrant backends, controlled by the `QDRANT_MODE` env var:

### In-Memory (default)

```bash
# Just start the API — Qdrant builds from embeddings.parquet on startup
rag_env/bin/uvicorn api.main:app
```

| Aspect | Performance |
|--------|-------------|
| Startup (first time) | ~35s (Spark + build index) |
| Startup (subsequent) | ~22s (model cached) |
| Per query | ~6-7s (rebuilds Qdrant per request) |

**Best for:** Quick evaluation, zero dependency setup.

### Docker

```bash
# Terminal 1: Start Qdrant (one-time, persists until docker compose down)
docker compose up -d

# Terminal 2: Start the API
QDRANT_MODE=docker rag_env/bin/uvicorn api.main:app
```

| Aspect | Performance |
|--------|-------------|
| Startup | ~9s |
| Per query | ~1s server-side |
| Index | Persists across restarts |

**Best for:** Development, faster iteration.

### Cloud

Refer to the [Qdrant Cloud free tier](https://qdrant.tech/) as an alternative. Set `QDRANT_MODE=cloud`, `QDRANT_CLOUD_URL`, and `QDRANT_CLOUD_API_KEY` in `.env`.

## Chat UI — Screenshots

<!--
  TODO: Replace with actual screenshots.
  Place images in assets/ directory and reference as:
  ![screenshot](assets/ragforge-chat-XX.png)

  Suggested screenshots:
-->

### 1. Cross-Document Synthesis

**Question:** Trace the evolution of TLS certificate management at NexusCore — what incidents were caused by cert expiration, what SOPs exist to prevent them, and what runbooks cover deployment of renewals?

> *Demonstrates: Retrieval across incidents, SOPs, and runbooks in a single answer.*

![TLS Certificate Evolution](assets/ragforge-chat-tls-evolution.png)

### 2. Multi-Incident Pattern Detection

**Question:** Were there multiple incidents involving Kafka? What patterns emerge across the Kafka broker failure and the replication factor degradation incidents?

> *Demonstrates: Cross-incident analysis and pattern detection.*

![Kafka Incidents](assets/ragforge-chat-kafka-patterns.png)

### 3. Procedural Knowledge — Pre-Deployment Checks

**Question:** Before deploying a TLS certificate renewal, what pre-deployment checks from the operational checklist must be completed, and which runbook details the exact steps?

> *Demonstrates: Checklist + runbook retrieval with actionable steps.*

![TLS Pre-Deployment](assets/ragforge-chat-tls-predeploy.png)

### 4. Post-Incident Process Retrieval

**Question:** After a SEV1 incident, what post-mortem process must be followed, and which checklist ensures all steps are completed?

> *Demonstrates: SOP + checklist cross-reference retrieval.*

![SEV1 Post-Mortem](assets/ragforge-chat-sev1-postmortem.png)

### 5. Cross-Category Onboarding Synthesis

**Question:** A new SRE engineer joins the team. In what order should they consume the onboarding guides, architecture notes, SOPs, and troubleshooting guides to build effective knowledge?

> *Demonstrates: Synthesis across onboarding docs, architecture, SOPs, and runbooks.*

![SRE Onboarding Path](assets/ragforge-chat-onboarding.png)

---

### How to take the screenshots

1. Start the server (Docker mode recommended):
   ```bash
   docker compose up -d
   QDRANT_MODE=docker rag_env/bin/uvicorn api.main:app
   ```
2. Open http://localhost:8000
3. Ask each question from the list above
4. Take a screenshot of the chat interface showing the answer + expand the sources section
5. Save as `ragforge-chat-{name}.png` in the `assets/` directory

## API Reference

### `GET /` — Chat UI

Returns the full HTML chat interface (Jinja2 + HTMX).

```bash
curl http://localhost:8000
```

### `POST /ask` — HTMX Endpoint

Accepts form data, returns an HTML fragment with user + assistant messages.

```bash
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "question=How do I restart a Kafka broker?&session_id=demo123"
```

### `POST /api/ask` — JSON Endpoint

Accepts JSON, returns structured data.

```bash
curl -X POST http://localhost:8000/api/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"What is the procedure for backing up a Postgres database?"}' \
  | python3 -m json.tool
```

**Response format:**

```json
{
  "question": "...",
  "answer": "...",
  "sources": [
    {
      "document_id": "backup-postgres-database-backup-and-restore",
      "score": 0.54,
      "source_file_name": "backup-2025-11-04-v2-postgres-database-backup-and-restore.md",
      "category": "Backup and recovery procedures"
    }
  ],
  "model": "deepseek/deepseek-v4-flash"
}
```

## Data Pipeline

Detailed pipeline scripts under `src/`:

| Step | Script | Input | Output |
|------|--------|-------|--------|
| Corpus generation | `src/generate_corpus.py` | — | `data/raw/{md,txt,docx}/` |
| Ingestion | `src/ingest_documents.py` | `data/raw/` | `data/processed/documents.parquet` |
| Chunking | `src/chunk_documents.py` | `documents.parquet` | `data/processed/chunks.parquet` |
| Embeddings | `src/generate_embeddings.py` | `chunks.parquet` | `data/curated/embeddings.parquet` |
| Qdrant index | `src/index_qdrant.py` | `embeddings.parquet` | Qdrant (memory/docker) |
| Retrieval | `src/retrieve_chunks.py` | Qdrant + model | Top-k chunks |
| Answering | `src/answer_question.py` | Chunks + OpenRouter | Grounded answer |

## Knowledge Corpus

175 synthetic enterprise documents for NexusCore Technologies, covering 10 categories:

| Category | Count |
|----------|-------|
| Incident reports | ~30 |
| SOPs | ~25 |
| Backup & recovery | ~20 |
| Architecture decisions | ~18 |
| Runbooks | ~15 |
| Troubleshooting guides | ~15 |
| Specifications | ~14 |
| Operational checklists | ~12 |
| Onboarding guides | ~10 |
| General documentation | ~16 |

Documents include multi-version files (v1, v2, v2-final) and cross-references between categories, simulating a realistic enterprise knowledge base.

## Evaluation Questions

`tmp/eval_questions.csv` contains 22 evaluation questions across 6 categories:

- **Cross-Document Synthesis** (Q01–Q05)
- **Version Tracking & Evolution** (Q06–Q09)
- **Incident Deep-Dive** (Q10–Q13)
- **Procedural Knowledge** (Q14–Q17)
- **Architecture Understanding** (Q18–Q20)
- **Cross-Format Retrieval** (Q21–Q22)

## Tech Stack

- **Python** — application code
- **PySpark** — ETL pipeline
- **Sentence Transformers** — `all-MiniLM-L6-v2` (384-dim embeddings)
- **Qdrant** — vector database (in-memory or Docker)
- **OpenRouter** — LLM access (`deepseek/deepseek-v4-flash`)
- **FastAPI + Jinja2 + HTMX** — API and frontend
- **OpenAI SDK** — OpenRouter-compatible LLM client
- **Docker** — optional Qdrant container

## Troubleshooting

### Known Issues

- **DOCX paragraph boundaries:** DOCX files use single newlines (`\n`) instead of double (`\n\n`), so the chunker treats them as single text blobs. Overlap still preserves context. To fix, join DOCX paragraphs with `\n\n` in `src/document_parsers.py`.
- **In-memory Qdrant rebuilds per query:** Each API request creates a fresh `:memory:` Qdrant instance. Use Docker mode for persistent, near-instant queries.
- **Model reload:** The embedding model is now cached as a module-level singleton and pre-warmed at API startup. No per-request reload.

### Rebuilding from scratch

```bash
# Regenerate the Qdrant index
JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64 rag_env/bin/python src/index_qdrant.py

# Regenerate embeddings
JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64 rag_env/bin/python src/generate_embeddings.py
```
