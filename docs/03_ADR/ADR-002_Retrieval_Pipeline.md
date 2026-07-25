# ADR-002: Retrieval as a Configurable Pipeline

**Status:** Accepted

---

## Context

Traditional RAG systems implement retrieval as a single operation.

Project Atlas supports multiple learning actions including:

- Summarization
- Explanation
- Comparison
- Revision
- Topic Search

Each requires different retrieval behavior.

---

## Decision

Implement retrieval as a configurable pipeline rather than a single retriever.

The pipeline may include:

- Hybrid Search
- MMR
- Reranker
- Context Expansion
- Per-resource Retrieval
- Merge Stage

depending on the learning objective.

---

## Consequences

### Positive

- Better retrieval quality
- Flexible architecture
- Easier future extensions
- Learning-action-aware behavior

### Negative

- More orchestration logic

---

## Alternatives Considered

Single Retriever

Rejected because one strategy cannot optimize every learning action.

---

## Lessons Learned

Retrieval is a process, not an algorithm.