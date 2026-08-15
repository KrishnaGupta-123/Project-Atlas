import sqlite3
import time

DB_PATH = "chat_history.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            chat_id TEXT NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            timestamp REAL NOT NULL
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS chat_summaries (
            chat_id TEXT PRIMARY KEY,
            summary TEXT NOT NULL DEFAULT '',
            updated_at REAL NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def add_message(chat_id: str, role: str, content: str):
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT INTO messages (chat_id, role, content, timestamp) VALUES (?, ?, ?, ?)",
        (chat_id, role, content, time.time())
    )
    conn.commit()
    conn.close()

def get_history(chat_id: str):
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute(
        "SELECT id, role, content FROM messages WHERE chat_id = ? ORDER BY timestamp ASC",
        (chat_id,)
    ).fetchall()
    conn.close()
    return [{"id": row[0], "role": row[1], "content": row[2]} for row in rows]

def delete_messages(chat_id: str, ids: list):
    if not ids:
        return
    conn = sqlite3.connect(DB_PATH)
    placeholders = ",".join("?" * len(ids))
    conn.execute(
        f"DELETE FROM messages WHERE chat_id = ? AND id IN ({placeholders})",
        (chat_id, *ids)
    )
    conn.commit()
    conn.close()

def get_summary(chat_id: str) -> str:
    conn = sqlite3.connect(DB_PATH)
    row = conn.execute(
        "SELECT summary FROM chat_summaries WHERE chat_id = ?",
        (chat_id,)
    ).fetchone()
    conn.close()
    return row[0] if row else ""

def save_summary(chat_id: str, summary: str):
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        INSERT INTO chat_summaries (chat_id, summary, updated_at)
        VALUES (?, ?, ?)
        ON CONFLICT(chat_id) DO UPDATE SET summary = excluded.summary, updated_at = excluded.updated_at
    """, (chat_id, summary, time.time()))
    conn.commit()
    conn.close()