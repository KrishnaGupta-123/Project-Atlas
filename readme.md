# Project Atlas

A learning companion built as a RAG system.

## Current status
Phase 1: basic RAG pipeline (ingest → embed → retrieve → generate) working locally with Chroma + HuggingFace.

## How to run
1. `pip install -r requirements.txt`
2. Add `HUGGINGFACE_API_TOKEN` to `.env`
3. `python ingestion.py` — ingests sample.txt into Chroma
4. `python query.py` — asks a test question

## Structure
- `ingestion.py` — chunks + embeds documents into Chroma
- `query.py` — retrieves relevant chunks, asks Claude/HF to answer
- `db/` — local Chroma vector store (gitignored)
