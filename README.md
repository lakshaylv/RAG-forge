# RAGForge

Production-style Retrieval Augmented Generation (RAG) platform for querying unstructured organizational knowledge.

## Getting Started

```bash
python3 -m venv rag_env
source rag_env/bin/activate
pip install -r requirements.txt
cp .env.example .env
# edit .env with your keys
```

## Overview

RAGForge is an end-to-end document intelligence platform that ingests unstructured documents, builds a searchable knowledge base, and provides source-grounded answers using semantic retrieval and large language models.

### Supported document formats

- PDF
- DOCX
- Markdown
- TXT

## Architecture

```
Documents
  → PySpark Ingestion Pipeline
  → Metadata Extraction
  → Semantic Chunking
  → DuckDB Metadata Layer
  → Sentence Transformer Embeddings
  → Qdrant Vector Database
  → Retriever
  → OpenRouter LLM
  → FastAPI API
```

## Planned Features

- Multi-format document ingestion
- Document metadata extraction
- Semantic chunk generation
- DuckDB metadata warehouse
- Vector similarity search
- Source-grounded question answering
- Citation support
- Retrieval evaluation utilities

## Knowledge Corpus

The project uses a mixed corpus consisting of publicly available technical documentation and synthetic enterprise documents (SOPs, runbooks, incident reports, operational notes, onboarding guides, and troubleshooting documents) to emulate a realistic organizational knowledge base.

## Tech Stack

- Python
- PySpark
- DuckDB
- Sentence Transformers
- Qdrant
- FastAPI
- OpenRouter
- HTMX (planned for frontend interactivity)
