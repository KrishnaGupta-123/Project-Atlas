import os
import chromadb
from chromadb.utils import embedding_functions
from huggingface_hub import InferenceClient
from dotenv import load_dotenv
from fastapi import FastAPI
import time
from chat_history_db import init_db, add_message, get_history,get_summary
from summarize_history import maybe_summarize

load_dotenv()

app = FastAPI()

# ---- Everything below runs ONCE, when the server starts ----
print("Loading model and connecting to Chroma...")
client = chromadb.PersistentClient(path="./db")
embed_fn = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
collection = client.get_or_create_collection("docs", embedding_function=embed_fn)
hf = InferenceClient(token=os.environ["HUGGINGFACE_API_TOKEN"])
print("Ready. Model loaded once, server is now waiting for requests.")
# ---- Nothing above this line runs again per request ----

init_db() 

def build_search_query(question: str, history: list) -> str:
    if not history:
        return question
    last_user_msg = next(
        (m["content"] for m in reversed(history) if m["role"] == "user"),
        ""
    )
    return f"{last_user_msg} {question}"

@app.get("/")
def home():
    return {"status": "Atlas query server is running"}


@app.post("/query")
def query(question: str, chat_id: str):
    maybe_summarize(chat_id, hf)  # runs BEFORE fetching history for this request

    history = get_history(chat_id)
    summary = get_summary(chat_id)
    add_message(chat_id, "user", question)

    search_query = build_search_query(question, history)
    results = collection.query(query_texts=[search_query], n_results=5)
    context = "\n\n".join(results["documents"][0])

    system_context = f"Answer using only this context:\n\n{context}"
    if summary:
        system_context = f"Conversation summary so far: {summary}\n\n{system_context}"

    messages = [
        {"role": "user", "content": system_context}
    ] + history + [{"role": "user", "content": question}]

    response = hf.chat_completion(model="HuggingFaceH4/zephyr-7b-beta", max_tokens=500, messages=messages)
    answer = response.choices[0].message.content

    add_message(chat_id, "assistant", answer)
    return {"answer": answer, "chat_id": chat_id, "summary": summary}