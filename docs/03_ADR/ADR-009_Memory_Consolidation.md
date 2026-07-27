# ADR-009: Memory Consolidation

**Status:** Accepted

**Date:** July 2026

---

# Context

The Reflection Engine produces candidate memories after analyzing a learning session.

However, these candidate memories should not be written directly into Long-Term Memory.

Reasons include:

* Existing memories may already contain similar information.
* New observations may contradict previous knowledge.
* Some candidate memories may not have sufficient confidence.
* Multiple observations may need to be merged into a single memory.

Persisting reflection output directly would produce unstable and inconsistent personalization.

---

# Decision

Introduce a dedicated **Memory Consolidator** responsible for converting candidate memories into stable long-term memories.

The Memory Consolidator becomes the only component permitted to modify Long-Term Memory.

---

# Responsibilities

The Memory Consolidator shall:

* Compare candidate memories with existing memories.
* Resolve conflicts.
* Merge compatible memories.
* Reject low-confidence observations.
* Decide whether to:

  * CREATE
  * UPDATE
  * MERGE
  * DELETE
  * IGNORE

The consolidator is responsible for persistence decisions, not memory extraction.

---

# Memory Update Examples

## Example 1 — Update

Existing Memory

```text
Preference

↓

Explanation Style

↓

Beginner
```

Candidate Memory

```text
Preference

↓

Explanation Style

↓

Advanced
```

Decision

```text
UPDATE
```

---

## Example 2 — Merge

Existing Memory

```text
Preference

↓

Visual Learning
```

Candidate Memory

```text
Preference

↓

Likes Mathematical Derivations
```

Decision

```text
MERGE
```

Both preferences complement each other.

---

## Example 3 — Ignore

Candidate Memory

```text
Weakness

↓

Recursion

Confidence: Low
```

Decision

```text
IGNORE
```

Additional evidence is required.

---

# Consequences

## Positive

* Stable long-term memory
* Centralized conflict resolution
* Cleaner architecture
* Consistent persistence behavior

---

## Negative

* Additional processing stage
* Requires well-defined consolidation policies

---

# Alternatives Considered

## Reflection Engine Directly Updates Memory

Rejected.

Reflection and persistence are separate responsibilities.

The Reflection Engine identifies potential memories.

The Memory Consolidator decides whether they should become long-term knowledge.

---

# Impact

Affected Components

* Reflection Engine
* Long-Term Memory
* Request Orchestrator

---

# Related ADRs

* ADR-006 Multi-Layer Memory
* ADR-007 Working Memory
* ADR-008 Reflection Engine

---

# Lessons Learned

Memory creation and memory persistence are different engineering problems and should be handled by separate components.
