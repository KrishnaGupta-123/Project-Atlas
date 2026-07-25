# ADR-005: Task-Aware Retrieval

**Status:** Accepted

---

## Context

Different learning actions require different retrieval behavior.

Examples:

Summarization

↓

Diverse Context

Comparison

↓

Balanced Per-Resource Retrieval

Explanation

↓

Highly Relevant Context

---

## Decision

Retrieval behavior shall depend on the detected learning action.

Configurable parameters include:

- Retrieval Strategy
- Retrieval Scope
- Chunk Count
- Context Expansion
- Reranking

---

## Consequences

### Positive

- Better answer quality
- More efficient retrieval
- Extensible design

### Negative

- Increased orchestration complexity

---

## Lessons Learned

The user's intent should determine retrieval behavior rather than a fixed retrieval configuration.