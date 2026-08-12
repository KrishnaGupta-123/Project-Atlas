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

@app.get("/")
def home():
    return {"status": "Atlas query server is running"}


@app.post("/query")
def query(question: str, chat_id: str):
    history = get_history(chat_id)
    print("history:",history)
    add_message(chat_id, "user", question)

    results = collection.query(query_texts=[question], n_results=3)
    context = "\n\n".join(results["documents"][0])
    print("Before message sent to the llm:\n",get_history(chat_id))

    messages = [
        {"role": "user", "content": f"Answer using only this context:\n\n{context}"}
    ] + history + [{"role": "user", "content": question}]

    response = hf.chat_completion(model="meta-llama/Llama-3.1-8B-Instruct", max_tokens=500, messages=messages)
    answer = response.choices[0].message.content

    add_message(chat_id, "assistant", answer)
    print(get_history(chat_id))
    return {"answer": answer, "chat_id": chat_id}