# RAGForge

Production-style Retrieval Augmented Generation (RAG) platform for querying unstructured organizational knowledge.

## Quick Start

```bash
# 1. Environment
python3 -m venv rag_env
source rag_env/bin/activate
pip install -r requirements.txt

# 2. Set your OpenRouter API key
cp .env.example .env
# edit .env — at minimum set OPENROUTER_API_KEY

# 3. Generate the vector index (first time only)
JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64 rag_env/bin/python src/index_qdrant.py

# 4. Start the API
rag_env/bin/uvicorn api.main:app --reload
```

Open http://localhost:8000 in your browser.

## Architecture

```
Documents (PDF, DOCX, MD, TXT)
  → PySpark Ingestion Pipeline
  → Metadata Extraction
  → Semantic Chunking (250-word windows, 50-word overlap)
  → Sentence Transformer Embeddings (all-MiniLM-L6-v2, 384-dim)
  → Qdrant Vector Database
  → Retriever (top-k similarity search)
  → OpenRouter LLM (deepseek/deepseek-v4-flash)
  → FastAPI API + Jinja2/HTMX Frontend
```

## Qdrant Modes

| Mode | Command | Startup | Use Case |
|------|---------|---------|----------|
| **In-memory** (default) | Just start the API | ~35s (rebuilds index) | Dev, zero-dependency |
| **Docker** | `docker compose up` then start API | Near-instant | Local dev, faster iteration |

### Docker mode

```bash
# Terminal 1: start Qdrant
docker compose up -d

# Terminal 2: start the API
QDRANT_MODE=docker rag_env/bin/uvicorn api.main:app --reload
```

The index persists in the `qdrant_storage` Docker volume across restarts.

### Cloud (alternative)

Set `QDRANT_MODE=cloud`, `QDRANT_CLOUD_URL`, and `QDRANT_CLOUD_API_KEY` in `.env`.
Refer to the [Qdrant Cloud free tier](https://qdrant.tech/) for setup.

## Data Pipeline

```
data/raw/{md,txt,docx}/          175 source documents (1.7 MB)
  ↓ src/ingest_documents.py
data/processed/documents.parquet  175 rows
  ↓ src/chunk_documents.py
data/processed/chunks.parquet     342 chunks
  ↓ src/generate_embeddings.py
data/curated/embeddings.parquet   342 embeddings (384-dim)
  ↓ src/qdrant_factory.py
Qdrant (memory|docker)            342 indexed points
  ↓ src/retrieve_chunks.py → src/answer_question.py
FastAPI → Jinja2 + HTMX frontend
```

## API Endpoints

| Endpoint | Method | Content-Type | Returns |
|----------|--------|-------------|---------|
| `/` | GET | — | HTML chat UI |
| `/ask` | POST | `application/x-www-form-urlencoded` | HTML fragment (HTMX) |
| `/api/ask` | POST | `application/json` | JSON |

### JSON API example

```bash
curl -X POST http://localhost:8000/api/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"How do I restart a Kafka broker?"}'
```

## Frontend

<!-- TODO: Add screenshots of the chat interface -->

The frontend uses **Jinja2 server-side templates** with **HTMX 2** for interactivity.
No JavaScript build tools or SPA frameworks.

To use, open `http://localhost:8000` in your browser and type a question.
The UI supports multi-turn conversation with expandable source citations below each answer.

*Screenshots to be added:*
- *Chat interface with a question and answer*
- *Expandable sources section*
- *Multi-turn conversation example*

## Knowledge Corpus

The project uses a mixed corpus of 175 synthetic enterprise documents for a fictional company **NexusCore Technologies** (product: PulseWatch, tools: Mercury, Aegis, Forge, Helios).

Coverage:
- Incident reports
- SOPs
- Runbooks
- Backup and recovery procedures
- Operational checklists
- Troubleshooting guides
- Onboarding guides
- Architecture decisions
- Specifications
- General documentation

## Tech Stack

- **Python** — application code
- **PySpark** — ETL pipeline
- **Sentence Transformers** — embedding generation
- **Qdrant** — vector database
- **OpenRouter** — LLM access
- **FastAPI + Jinja2 + HTMX** — API and frontend
- **Docker** — optional Qdrant container
