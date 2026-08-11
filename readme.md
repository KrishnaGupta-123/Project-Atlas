# Project Atlas

A learning companion built as a RAG system.

## Current status
Phase 1: basic RAG pipeline (ingest → embed → retrieve → generate) working locally with Chroma + HuggingFace.

## How to run
1. `pip install -r requirements.txt`
2. Add `HUGGINGFACE_API_TOKEN` to `.env`
3. `python ingestion.py` — ingests sample.txt into Chroma
4. `uvicorn app:app --reload` — starts the query server
5. Open `http://127.0.0.1:8000/docs` to test queries interactively

## Structure
- `ingestion.py` — chunks + embeds documents into Chroma (run manually when adding docs)
- `app.py` — FastAPI server; loads model once at startup, exposes `/query` for retrieval + generation
- `db/` — local Chroma vector store (gitignored)
