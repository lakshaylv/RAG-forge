# RAGForge

Production-scale Retrieval Augmented Generation (RAG) platform built on PySpark — not pandas — for querying unstructured organizational knowledge. Designed for a fictional company **NexusCore Technologies** (product: PulseWatch, tools: Mercury, Aegis, Forge, Helios).

Ingests multi-format documents (PDF, DOCX, MD, TXT), builds a vector-searchable knowledge base, and provides source-grounded answers via LLM. The entire ETL pipeline runs on PySpark, making it suitable for datasets that don't fit in memory.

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

## Chat UI — Screenshots

### Cross-Document Root Cause Analysis

Traces the relationship between a PulseWatch alert processor memory leak and a Mercury data pipeline backlog — two seemingly unrelated incidents — and identifies their shared root cause pattern across architecture notes and troubleshooting guides.

![PulseWatch & Mercury](assets/ragforge-chat-pulsewatch-mercury.png)

### Post-Incident Process Retrieval

Walks through the complete SEV1 post-mortem workflow: what process must be followed, which checklist governs each step, and how SOPs and checklists cross-reference each other to ensure nothing is missed.

![SEV1 Post-Mortem](assets/ragforge-chat-sev1-postmortem.png)

### Cross-Category Onboarding Synthesis

A new SRE engineer needs to consume onboarding guides, architecture notes, SOPs, and troubleshooting guides in the right order. The system synthesises a recommended learning path across four document categories.

![SRE Onboarding Path](assets/ragforge-chat-onboarding.png)

### Multi-Turn Progressive Reasoning

Three-turn conversation: identifies the root cause of a Kafka broker failure, then discovers related Kafka incidents, and finally identifies the common pattern across all of them — with each turn refining context from the previous.

![Multi-Turn Kafka](assets/ragforge-chat-multi-turn.png)

## Pipeline

| Step | Script | Input | Output |
|------|--------|-------|--------|
| Corpus generation | `src/generate_corpus.py` | — | `data/raw/{md,txt,docx}/` |
| Ingestion | `src/ingest_documents.py` | `data/raw/` | `data/processed/documents.parquet` |
| Chunking | `src/chunk_documents.py` | `documents.parquet` | `data/processed/chunks.parquet` |
| Embeddings | `src/generate_embeddings.py` | `chunks.parquet` | `data/curated/embeddings.parquet` |
| Qdrant index | `src/index_qdrant.py` | `embeddings.parquet` | Qdrant (in-memory / Docker / cloud) |
| Retrieval | `src/retrieve_chunks.py` | Qdrant + embedding model | Top-k chunks |
| Answering | `src/answer_question.py` | Chunks + OpenRouter | Grounded answer |

Each step can be run independently. The API orchestrates the full pipeline automatically on startup.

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

## Qdrant Modes

### In-Memory (default)

```bash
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
docker compose up -d
QDRANT_MODE=docker rag_env/bin/uvicorn api.main:app
```

| Aspect | Performance |
|--------|-------------|
| Startup | ~9s |
| Per query | ~1s server-side |
| Index | Persists across restarts |

**Best for:** Development, faster iteration.

### Cloud

Refer to [Qdrant Cloud free tier](https://qdrant.tech/). Set `QDRANT_MODE=cloud`, `QDRANT_CLOUD_URL`, and `QDRANT_CLOUD_API_KEY` in `.env`.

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

| Category | Questions | Description |
|----------|-----------|-------------|
| Cross-Document Synthesis | Q01–Q05 | Trace topics across incidents, SOPs, runbooks |
| Version Tracking & Evolution | Q06–Q09 | Track how processes changed across doc versions |
| Incident Deep-Dive | Q10–Q13 | Investigate root causes, timelines, patterns |
| Procedural Knowledge | Q14–Q17 | Extract checklists, pre-deployment steps |
| Architecture Understanding | Q18–Q20 | Explain system design decisions |
| Cross-Format Retrieval | Q21–Q22 | Answers across different file formats |

## Project Structure

```
.
├── api/
│   ├── main.py                  FastAPI application
│   └── templates/
│       └── index.html           Jinja2 chat UI
├── assets/
│   ├── ragforge-chat-pulsewatch-mercury.png
│   ├── ragforge-chat-sev1-postmortem.png
│   ├── ragforge-chat-onboarding.png
│   └── ragforge-chat-multi-turn.png
├── data/
│   ├── raw/{md,txt,docx,pdf}/   Source documents
│   ├── processed/                Parquet artifacts (documents, chunks)
│   └── curated/                  Embeddings parquet
├── src/
│   ├── generate_corpus.py        Synthetic document generator
│   ├── ingest_documents.py       PySpark ingestion pipeline
│   ├── chunk_documents.py        Paragraph-based chunking
│   ├── generate_embeddings.py    Embedding generation
│   ├── index_qdrant.py           Qdrant index builder
│   ├── retrieve_chunks.py        Semantic search
│   ├── answer_question.py        LLM answer generation
│   ├── qdrant_factory.py         Qdrant client factory
│   └── document_parsers.py       Multi-format document parser
├── tmp/
│   ├── eval_questions.csv        22 evaluation questions
│   ├── explore_chunks.py         Chunk inspection utility
│   └── explore_documents.py      Document inspection utility
├── docker-compose.yml
├── requirements.txt
└── .env.example
```

## Tech Stack

| Component | Technology |
|-----------|------------|
| Language | Python 3.12+ |
| ETL | PySpark |
| Embeddings | Sentence Transformers (`all-MiniLM-L6-v2`, 384-dim) |
| Vector DB | Qdrant (in-memory / Docker / cloud) |
| LLM | OpenRouter (`deepseek/deepseek-v4-flash`) |
| API | FastAPI |
| Frontend | Jinja2 + HTMX |
| LLM Client | OpenAI SDK (OpenRouter-compatible) |
| Containerization | Docker (Qdrant) |

## Troubleshooting

### Known Issues

- **DOCX paragraph boundaries:** DOCX files use single newlines (`\n`) instead of double (`\n\n`), so the chunker treats them as single text blobs. Overlap still preserves context. To fix, join DOCX paragraphs with `\n\n` in `src/document_parsers.py`.
- **In-memory Qdrant rebuilds per query:** Each API request creates a fresh `:memory:` Qdrant instance. Use Docker mode for persistent, near-instant queries.
- **Model reload:** The embedding model is now cached as a module-level singleton and pre-warmed at API startup. No per-request reload.

### Rebuilding from scratch

```bash
JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64 rag_env/bin/python src/index_qdrant.py
JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64 rag_env/bin/python src/generate_embeddings.py
```
