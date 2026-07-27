# ADR-007: Working Memory

**Status:** Accepted

**Date:** July 2026

---

# Context

Immediately persisting user observations into long-term memory creates unstable personalization.

Users frequently:

* Change their mind
* Learn concepts during a session
* Correct previous statements
* Refine preferences

Long-term memory should not fluctuate after every interaction.

---

# Decision

Introduce **Working Memory** as a temporary structured memory layer.

Working Memory exists only during an active learning session.

Its purpose is to accumulate evidence before long-term persistence.

---

# Responsibilities

Working Memory shall:

* Store temporary observations
* Maintain candidate memories
* Track confidence
* Support periodic reflection
* Avoid unnecessary database updates

Working Memory is never considered permanent storage.

---

# Confidence

Each observation maintains an internal confidence value.

Example:

```text
Possible Weakness

↓

Dynamic Programming

Confidence: Medium
```

Confidence influences future consolidation decisions.

---

# Lifecycle

```text
Conversation

↓

Working Memory

↓

Reflection

↓

Updated Working Memory

↓

Memory Consolidation

↓

Long-Term Memory
```

---

# Consequences

## Positive

* Reduces noisy memory updates
* Improves memory quality
* Enables gradual learning
* Supports evidence accumulation

---

## Negative

* Additional in-session state
* Requires periodic reflection

---

# Alternatives Considered

### Immediate Persistence

Rejected.

Immediate persistence causes unstable long-term memory and unnecessary updates.

---

# Impact

Affected Components

* Session Manager
* Reflection Engine
* Memory Consolidator

---

# Related ADRs

* ADR-006 Multi-Layer Memory
* ADR-008 Reflection Engine

---

# Lessons Learned

Temporary observations should mature before becoming long-term learner knowledge.
