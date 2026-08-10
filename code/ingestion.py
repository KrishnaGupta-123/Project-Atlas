import chromadb
from chromadb.utils import embedding_functions
import time

start=time.perf_counter()
client = chromadb.PersistentClient(path="./db")
embed_fn = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
collection = client.get_or_create_collection("docs", embedding_function=embed_fn)

def chunk_text(text, size=500, overlap=50):
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start:start+size])
        start += size - overlap
    return chunks

with open("sample.txt", encoding='utf-8') as f:
    text = f.read()

chunks = chunk_text(text)
collection.add(
    documents=chunks,
    ids=[f"chunk_{i}" for i in range(len(chunks))]
)
total_time=time.perf_counter() - start
print(f"Ingested {len(chunks)} chunks")
print("Total_time_Taken:",total_time)
print(collection)