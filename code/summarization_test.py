"""
Tests the summarization pipeline end to end against a running app.py server.
Run `uvicorn app:app` in one terminal, then run this script in another.

Sends a name early in the conversation, pads with filler questions to force
the summarization trigger (RAW_BUFFER_MAX = 15), then asks for the name back
to confirm it survived being folded into the summary.
"""

import requests

BASE_URL = "http://127.0.0.1:8000/query"
CHAT_ID = "summary_test_3"

# Message 1-2: plant a detail that should survive summarization
seed_messages = [
    "Hi, my name is Krishna and I'm building a project called Atlas.",
    "Got it — what is mcp?",  # keeps the conversation on-topic for retrieval too
]

# Filler questions to pad the buffer past RAW_BUFFER_MAX (15)
filler_questions = [
    "who created mcp?",
    "when was mcp created?",
    "what companies are early adopters of mcp?",
    "what tools does mcp support?",
    "what are the components of mcp?",
    "how do developers start building with mcp?",
    "what is claude desktop?",
    "does claude for work support mcp?",
    "what problem does mcp solve?",
    "is mcp open source?",
    "what companies contributed feedback on mcp?",
    "how does mcp replace fragmented integrations?",
]

# The actual test: does the name survive?
recall_question = "What is my name?"


def send(question: str):
    response = requests.post(BASE_URL, params={"question": question, "chat_id": CHAT_ID})
    data = response.json()
    print(f"\nQ: {question}")
    print(f"A: {data.get('answer')}")
    if "summary" in data:
        print(f"[summary so far]: {data['summary']!r}")
    return data


if __name__ == "__main__":
    print("=== Seeding conversation with name ===")
    for q in seed_messages:
        send(q)

    print("\n=== Sending filler questions to trigger summarization ===")
    for i, q in enumerate(filler_questions, start=1):
        data = send(q)
        if data.get("summary"):
            print(f"  --> Summarization triggered at filler question #{i}")

    print("\n=== Testing recall ===")
    send(recall_question)