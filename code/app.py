import os
import chromadb
from chromadb.utils import embedding_functions
from huggingface_hub import InferenceClient
from dotenv import load_dotenv
from fastapi import FastAPI
import time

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


@app.get("/")
def home():
    return {"status": "Atlas query server is running"}


@app.post("/query")
def query(question: str):
    start=time.perf_counter()
    results = collection.query(query_texts=[question], n_results=3)
    context = "\n\n".join(results["documents"][0])

    response = hf.chat_completion(
        model="meta-llama/Llama-3.1-8B-Instruct",
        max_tokens=500,
        messages=[{
            "role": "user",
            "content": f"Answer using only this context:\n\n{context}\n\nQuestion: {question}"
        }]
    )
    answer = response.choices[0].message.content
    response_time=time.perf_counter() - start
    print("\nUser:",question)
    print("\nAi:",answer)
    print("\nResponse time:",response_time)
    return {"question": question,
             "answer": answer,
             "Response_time":response_time}