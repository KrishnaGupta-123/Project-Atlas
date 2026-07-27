# ADR-008: Reflection Engine

**Status:** Accepted

**Date:** July 2026

---

# Context

Extracting memory immediately after every user message leads to:

* High LLM usage
* Increased latency
* Low-quality memory
* Poor understanding of learning progression

Memory should capture the learning journey rather than isolated statements.

---

# Decision

Introduce a **Reflection Engine** responsible for periodically analyzing learning interactions and proposing candidate long-term memories.

Reflection shall execute:

* Every N conversation turns
* At explicit session termination

Reflection updates Working Memory throughout the session and produces a final reflection before consolidation.

---

# Responsibilities

The Reflection Engine shall:

* Analyze recent interactions
* Detect meaningful learning changes
* Identify preferences
* Identify strengths
* Identify weaknesses
* Detect progress
* Produce structured candidate memories

The Reflection Engine does **not** modify long-term memory directly.

---

# Output

Reflection produces a structured Reflection Report.

Example:

```json
[
  {
    "category": "progress",
    "key": "attention",
    "value": "Understood after visual explanation",
    "confidence": 0.95
  }
]
```

The report is forwarded to the Memory Consolidator.

---

# Consequences

## Positive

* Higher quality memory
* Lower LLM usage
* Better personalization
* Reflection-based learning
* Separation of responsibilities

---

## Negative

* Additional background processing
* Delayed persistence

---

# Alternatives Considered

### Immediate Memory Extraction

Rejected.

Immediate extraction observes individual messages rather than learning progression.

---

# Impact

Affected Components

* Working Memory
* Memory Consolidator
* Request Orchestrator

---

# Related ADRs

* ADR-006 Multi-Layer Memory
* ADR-007 Working Memory
* ADR-009 Memory Consolidation

---

# Lessons Learned

Reflection is more valuable than extraction.

Long-term learner understanding emerges from observing progress over time rather than reacting to isolated messages.
