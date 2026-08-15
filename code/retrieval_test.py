"""
Standalone retrieval testing — no FastAPI, no LLM calls.
Compares reformulation strategies (last-turn vs full-concat) and n_results
values in isolation, so retrieval quality can be judged without generation
quality muddying the comparison.
"""

import chromadb
from chromadb.utils import embedding_functions

client = chromadb.PersistentClient(path="./db")
embed_fn = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
collection = client.get_or_create_collection("docs", embedding_function=embed_fn)


# ---- Reformulation strategies under test ----

def last_turn_only(history_questions: list, current_question: str) -> str:
    if not history_questions:
        return current_question
    return f"{history_questions[-1]} {current_question}"


def full_concat(history_questions: list, current_question: str) -> str:
    return " ".join(history_questions + [current_question])


STRATEGIES = {
    "last_turn": last_turn_only,
    "full_concat": full_concat,
}

N_RESULTS_OPTIONS = [3, 5]


# ---- Test conversation sequences ----
# Each sequence is a list of questions asked in order, simulating one chat.
# Add more sequences here as you test more cases.

TEST_SEQUENCES = [
    # Baseline: straightforward follow-up chain, all on-topic
    ["what is mcp?", "who created it?", "when and why was it created?"],

    # Topic switch mid-conversation (issue 8): does reformulation pollute
    # a fresh, unrelated question with leftover MCP context?
    ["what is mcp?", "who created it?", "what's the capital of France?"],

    # Long conversation, relevant context is several turns back (issue 9):
    # by turn 5, does reformulation still surface chunks relevant to the
    # very first topic, or has it drifted / lost it entirely?
    [
        "what is mcp?",
        "who created it?",
        "what companies are early adopters?",
        "what tools do they use it with?",
        "why did they build this in the first place?",
    ],

    # Self-contained follow-up (issue 12): a question that doesn't actually
    # need conversation history — does reformulation help, hurt, or do
    # nothing here?
    ["what is mcp?", "what programming languages does the MCP SDK support?"],

    # Ambiguous pronoun reference: "it" could plausibly refer to more than
    # one thing if the conversation had branched — stress test for whether
    # last-turn-only picks up the wrong antecedent
    ["what is mcp?", "what is claude desktop?", "how does it use mcp?"],

    # Single-turn, no history at all — sanity check that both strategies
    # degrade to the same behavior when there's nothing to reformulate with
    ["what is mcp?"],
]


# ---- Runner ----

def run_tests():
    for seq_idx, sequence in enumerate(TEST_SEQUENCES):
        print(f"\n{'#' * 60}")
        print(f"SEQUENCE {seq_idx}: {sequence}")
        print(f"{'#' * 60}")

        for strategy_name, strategy_fn in STRATEGIES.items():
            for n_results in N_RESULTS_OPTIONS:
                print(f"\n--- strategy={strategy_name}, n_results={n_results} ---")

                history_questions = []
                for question in sequence:
                    search_query = strategy_fn(history_questions, question)
                    results = collection.query(query_texts=[search_query], n_results=n_results)

                    chunk_ids = results["ids"][0]
                    distances = [round(d, 3) for d in results["distances"][0]]

                    print(f"  Q: {question!r}")
                    print(f"  search_query: {search_query!r}")
                    print(f"  chunks: {chunk_ids}")
                    print(f"  distances: {distances}")

                    history_questions.append(question)


if __name__ == "__main__":
    run_tests()