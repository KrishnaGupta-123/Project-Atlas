# ADR-006: Multi-Layer Memory Architecture

**Status:** Accepted

**Date:** July 2026

---

# Context

Project Atlas aims to become a long-term AI learning companion rather than a conversational chatbot.

Treating all information as conversation history makes it difficult to distinguish between temporary context and persistent learner characteristics.

A single memory store would mix transient conversations with long-term learner knowledge, increasing complexity and reducing retrieval quality.

---

# Decision

Adopt a multi-layer memory architecture.

The memory system shall consist of three logical layers:

* Session Memory
* Working Memory
* Long-Term Memory

The Knowledge Repository is intentionally excluded from the Memory System because it represents shared knowledge rather than user-specific memory.

---

# Responsibilities

### Session Memory

Maintains conversational continuity.

Stores:

* Recent messages
* Chat history
* Session context

Destroyed when the session ends.

---

### Working Memory

Maintains temporary structured observations.

Stores hypotheses about the learner until sufficient evidence exists for long-term persistence.

Examples:

* Possible preference
* Possible weakness
* Possible learning style

---

### Long-Term Memory

Stores stable learner knowledge.

Examples include:

* Preferences
* Goals
* Constraints
* Learning Style
* Strengths
* Weak Areas
* Learning Progress

---

# Consequences

## Positive

* Clear separation of concerns
* Reduced noisy updates
* Better personalization
* Easier maintenance
* Extensible memory architecture

---

## Negative

* Additional architectural complexity
* Requires memory consolidation

---

# Alternatives Considered

## Single Memory Store

Rejected.

A single storage layer cannot effectively distinguish temporary observations from persistent learner characteristics.

---

# Impact

Affected Components:

* Request Orchestrator
* Memory Retrieval
* Reflection Engine
* Memory Consolidator

---

# Related ADRs

* ADR-001 Request Orchestrator
* ADR-008 Reflection Engine
* ADR-009 Memory Consolidation

---

# Lessons Learned

Different kinds of knowledge evolve at different rates.

Memory architecture should reflect this reality rather than treating all information equally.
