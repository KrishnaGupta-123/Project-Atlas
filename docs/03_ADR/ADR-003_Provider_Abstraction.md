# ADR-003: Provider Abstraction

**Status:** Accepted

---

## Context

Project Atlas depends on infrastructure services including:

- LLMs
- Embedding Models
- Vector Databases

Direct dependencies would tightly couple business logic to implementation.

---

## Decision

All infrastructure providers shall be accessed through abstraction interfaces.

Examples include:

- LLM Interface
- Embedding Interface
- Vector Store Interface

---

## Consequences

### Positive

- Provider independence
- Easier migrations
- Simplified testing
- Better maintainability

### Negative

- Additional abstraction layer

---

## Lessons Learned

Business logic should depend on interfaces rather than infrastructure implementations.