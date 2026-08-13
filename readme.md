# Project Atlas

A learning companion built as a RAG system.

## Current status
Phase 1: RAG pipeline with conversation memory, running as a persistent
FastAPI server (model loads once at startup). Retrieval reformulation
for follow-up questions in progress. Ingestion is still single-file
plain text only.

## How to run
1. `pip install -r requirements.txt`
2. Add `HUGGINGFACE_API_TOKEN` to `.env`
3. `python ingestion.py` — ingests sample.txt into Chroma
4. `uvicorn app:app` — starts the query server (add `--reload` only
   while actively editing app.py; it reloads the model on every code
   change)
5. Open `http://127.0.0.1:8000/docs` to test queries interactively.
   `/query` requires both `question` and `chat_id` — reuse the same
   `chat_id` to continue a conversation with memory.

## Structure
- `ingestion.py` — chunks + embeds documents into Chroma (run manually when adding docs)
- `app.py` — FastAPI server; loads model once at startup, exposes
  `/query` for retrieval + generation, uses conversation history per chat_id
- `db.py` — SQLite-backed conversation history (chat_id, role, content, timestamp)
- `db/` — local Chroma vector store (gitignored)
- `chat_history.db` — SQLite conversation history (gitignored)
