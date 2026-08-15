from chat_history_db import get_history,get_summary,save_summary,delete_messages
RAW_BUFFER_MAX = 15
SUMMARIZE_CHUNK = 5

SUMMARIZATION_PROMPT = """You are maintaining a running summary of a conversation for later reference.

Current summary so far:
{current_summary}

New messages to fold into the summary:
{new_messages}

Update the summary to include the new messages. Rules:
- Preserve ALL names, facts, decisions, and details the user stated, even if minor or seemingly unimportant — do not compress these away in favor of the general topic
- Keep the summary concise, but never at the cost of dropping a specific detail the user mentioned
- Write it in third person, plain prose, no bullet points needed
- Output ONLY the updated summary text, nothing else — no preamble, no explanation

Updated summary:"""


def maybe_summarize(chat_id: str, hf_client):
    history = get_history(chat_id)  # ordered oldest -> newest, now includes "id"

    if len(history) < RAW_BUFFER_MAX:
        return  # buffer hasn't hit the threshold yet, no LLM call

    to_summarize = history[:SUMMARIZE_CHUNK]  # oldest N
    current_summary = get_summary(chat_id)

    new_messages_text = "\n".join(
        f"{m['role']}: {m['content']}" for m in to_summarize
    )

    prompt = SUMMARIZATION_PROMPT.format(
        current_summary=current_summary if current_summary else "(no summary yet)",
        new_messages=new_messages_text
    )

    response = hf_client.chat_completion(
        model="meta-llama/Llama-3.1-8B-Instruct",
        max_tokens=500,
        messages=[{"role": "user", "content": prompt}]
    )
    updated_summary = response.choices[0].message.content

    save_summary(chat_id, updated_summary)
    delete_messages(chat_id, ids=[m["id"] for m in to_summarize])