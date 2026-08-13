import os
import chromadb
from chromadb.utils import embedding_functions
from huggingface_hub import InferenceClient
from dotenv import load_dotenv
from fastapi import FastAPI
import time
from chat_history_db import init_db, add_message, get_history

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
    history = get_history(chat_id)
    add_message(chat_id, "user", question)

    search_query = build_search_query(question, history)

    results = collection.query(query_texts=[search_query], n_results=3)

    print("Question:",question)
    print("=" * 20)

    print("search_query:",search_query)
    print("=" * 20)

    print("\nRetrived chunks:\n",results['ids'])
    print("=" * 20)

    print("\nRetrived chunks content:\n",results['documents'])
    print("=" * 20)

    print("\nRetrived chunks distances:\n",results['distances'])
    context = "\n\n".join(results["documents"][0])


    messages = [
        {"role": "user", "content": f"Answer using only this context:\n\n{context}"}
    ] + history + [{"role": "user", "content": question}]

    response = hf.chat_completion(model="meta-llama/Llama-3.1-8B-Instruct", max_tokens=500, messages=messages)
    answer = response.choices[0].message.content

    add_message(chat_id, "assistant", answer)
    print("=" * 10)
    print("\n")
    print(get_history(chat_id))
    return {"answer": answer, "chat_id": chat_id}