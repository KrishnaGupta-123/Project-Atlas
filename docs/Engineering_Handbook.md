# Engineering Principle 01

## Prefer Interfaces Over Implementations

Business logic should depend on abstractions rather than infrastructure implementations.

Examples:

- LLM Interface
- Embedding Interface
- Vector Store Interface

This minimizes vendor lock-in and improves maintainability.

---

# Engineering Principle 02

## Normalize Early

Every knowledge source should become a common Document representation before entering downstream pipelines.

This enables reusable AI components and reduces coupling.

---

# Engineering Principle 03

## Retrieval Is a Pipeline

Retrieval should be viewed as a configurable pipeline composed of multiple stages rather than a single algorithm.

Pipeline stages should be selected based on the user's learning objective.

---

# Engineering Principle 04

## User Intent Drives Execution

Execution should be planned around the user's learning objective instead of applying identical processing to every request.

Learning actions determine:

- Retrieval strategy
- Retrieval scope
- Context expansion
- Chunk count
- Prompt selection
- Model selection

---

# Engineering Principle 05

## Build Trust Before Coverage

When sufficient evidence cannot be found, Atlas should communicate uncertainty rather than generate unsupported answers.

Trust is a product feature.