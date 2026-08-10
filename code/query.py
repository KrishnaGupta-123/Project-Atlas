import os
import chromadb
from chromadb.utils import embedding_functions
from huggingface_hub import InferenceClient
from dotenv import load_dotenv
import time
load_dotenv()
start=time.perf_counter()
client = chromadb.PersistentClient(path="./db")
embed_fn = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
collection = client.get_or_create_collection("docs", embedding_function=embed_fn)
after_model_load=time.perf_counter()
model_load_time=after_model_load - start 
question = "What is MCP?"
results = collection.query(query_texts=[question], n_results=3)
context = "\n\n".join(results["documents"][0])

hf=InferenceClient(token=os.environ['HUGGINGFACE_API_TOKEN'])
response = hf.chat_completion(
    model="meta-llama/Llama-3.1-8B-Instruct",
    max_tokens=500,
    messages=[{
        "role": "user",
        "content": f"Answer using only this context:\n\n{context}\n\nQuestion: {question}"
    }]
)
model_response_time=time.perf_counter() - after_model_load
print(response.choices[0]['message']['content'])
print("\n")
print(f"model_load_time:{model_load_time}\nmodel_response_time:{model_response_time}")