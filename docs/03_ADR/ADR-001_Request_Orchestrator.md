# ADR-001: Introduce Request Orchestrator

**Status:** Accepted

**Date:** YYYY-MM-DD

---

## Context

As Project Atlas evolved, multiple execution decisions became dependent on the user's learning objective.

Examples include:

- Selecting the retrieval strategy
- Selecting retrieval scope
- Choosing chunk count
- Enabling context expansion
- Selecting rerankers
- Selecting prompt templates
- Selecting the most appropriate LLM

Distributing this logic across multiple components would tightly couple the AI pipeline and reduce maintainability.

---

## Decision

Introduce a central **Request Orchestrator** responsible for planning the execution of every user request.

The Request Orchestrator coordinates the AI pipeline but does not perform retrieval, generation, memory, or storage itself.

---

## Responsibilities

- Identify Learning Action
- Select Retrieval Strategy
- Select Retrieval Scope
- Configure Dynamic Retrieval
- Decide Context Expansion
- Select Prompt Template
- Select LLM
- Build Execution Plan

---

## Consequences

### Positive

- Single location for execution planning
- Easy addition of future learning actions
- Cleaner separation of concerns
- Simplified testing
- Highly extensible

### Negative

- Additional orchestration layer
- Slight increase in implementation complexity

---

## Alternatives Considered

### Direct Pipeline

User

↓

Retriever

↓

LLM

Rejected because retrieval behavior varies significantly across learning actions.

---

## Why this decision may change

Future agentic workflows may extend the Request Orchestrator into a more general execution planner.

---

## Lessons Learned

As AI systems evolve, orchestration responsibilities naturally emerge. Centralizing execution planning improves maintainability without coupling business logic to implementation details.