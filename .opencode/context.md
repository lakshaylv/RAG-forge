# RAGForge — Project Context

## Project Goals

- Learn modern Retrieval Augmented Generation systems.
- Build a production-style document intelligence platform.
- Emphasize data engineering principles throughout the pipeline.

## Development Conventions

- Pipeline scripts under `src/` should remain minimal and production-oriented.
- Experimental, validation, and debugging scripts belong under `tmp/`.
- Data processing should prioritize PySpark over pandas where appropriate.
- Keep the initial implementation simple and iterative.
- Avoid premature optimization and advanced RAG techniques until the MVP works.

## MVP Phases

1. Synthetic corpus generation
2. Document ingestion
3. Document metadata parquet generation
4. Semantic chunk generation
5. Chunk parquet generation
6. DuckDB metadata layer
7. Embedding generation
8. Qdrant indexing
9. Retrieval pipeline
10. OpenRouter integration
11. FastAPI API

## Current State

**Phase:** MVP Phase 1 (Synthetic corpus generation) — **COMPLETE**

### Actions Performed

- **Phase 1 — Synthetic corpus generation:**
  - Installed `python-docx` in `rag_env`
  - Wrote `src/generate_corpus.py` — generates 175 realistic enterprise documents for fictional company **NexusCore Technologies** (product: PulseWatch, internal tools: Mercury, Aegis, Forge, Helios)
  - Generated **100 Markdown** → `data/raw/md/`
  - Generated **50 TXT** → `data/raw/txt/`
  - Generated **25 DOCX** → `data/raw/docx/`
  - 10 document categories: SOPs, Incident reports, Deployment runbooks, Onboarding guides, Meeting notes, Architecture notes, Troubleshooting guides, Data pipeline documentation, Backup and recovery procedures, Operational checklists
  - Cross-references between documents, versioned docs (v1/v2/v2-final), realistic filenames with dates
- Created `tmp/eval_questions.csv` — 22 deep evaluation questions with expected answers and source document references, across 6 categories (Cross-Document Synthesis, Version Tracking & Evolution, Incident Deep-Dive, Procedural Knowledge, Architecture Understanding, Cross-Format Retrieval)
- Earlier scaffolding (dirs, gitignore, venv, git init, etc.)

### Troubleshooting

- **Bug #1:** `NameError` from walrus operator (`:=`) inside f-string in `incident_content()`. Python 3.12 doesn't evaluate inline expressions in f-strings that way. **Fix:** Moved `topic_lower = topic.lower()` before the f-string.
- **Bug #2:** Format assignment logic assigned all specs as "md" because MD quotas consumed all specs before TXT/DOCX got a turn (specs per category < total desired formats). **Fix:** Rewrote format allocation to proportionally scale MD/TXT/DOCX quotas to available specs per category.
- **Bug #3:** Insufficient spec topics per category to reach 175 files. **Fix:** Expanded topic lists — SOPs 15→23, Incident reports 15→30, Runbooks 12→20, Onboarding 10→17, Meeting notes 10→18, Architecture notes 10→15, Troubleshooting 10→18, Data pipeline 8→15, Backup 5→10, Checklists 5→9.
- **Bug #4:** Leftover files from previous runs in `data/raw/`. **Fix:** Cleaned directories before final run.
