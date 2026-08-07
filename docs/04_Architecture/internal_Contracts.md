# Internal Contracts

## Purpose

Internal Contracts define how major architectural components communicate with one another.

Their primary objective is to keep components loosely coupled by exchanging well-defined objects instead of numerous function parameters.

Rather than exposing internal implementation details, every service receives a plan describing **what** should be executed and returns a result describing **what** was produced.

This ensures that planning remains independent from execution and that services can evolve internally without affecting the rest of the system.

---

# Design Philosophy

Atlas follows four fundamental principles for internal communication.

1. The Request Orchestrator performs planning.
2. Services execute plans.
3. Services never communicate directly with one another.
4. Every service communicates using explicit contracts.

Planning and execution remain separate throughout the system.

---

# Contract Hierarchy

```
User Request
      │
      ▼
Request Orchestrator
      │
      ▼
ExecutionPlan
      │
 ┌────┼──────────────┐
 │    │              │
 ▼    ▼              ▼
RetrievalPlan   MemoryPlan   GenerationPlan
 │                │              │
 ▼                ▼              ▼
Knowledge      Memory        Generation
 Service        Service        Service
 │                │              │
 ▼                ▼              ▼
KnowledgeResult MemoryResult GenerationResult
```

---

# ExecutionPlan

## Purpose

The Execution Plan represents the complete strategy for answering a user request.

It is created only once by the Request Orchestrator before any execution begins.

Services never modify the Execution Plan.

---

## Responsibilities

The Execution Plan decides

- Learning Action
- Retrieval Strategy
- Memory Strategy
- Generation Strategy

It does **not** perform execution.

---

## Structure

```
ExecutionPlan
│
├── learning_action
├── retrieval_plan
├── memory_plan
└── generation_plan
```

---

# RetrievalPlan

## Purpose

Defines how knowledge retrieval should be performed.

The Knowledge Service executes the Retrieval Plan without making planning decisions.

---

## Responsibilities

Defines

- Workspace
- Retrieval Strategy
- Retrieval Scope
- Top-K
- Context Expansion
- Reranker Usage

---

## Structure

```
RetrievalPlan

workspace_id

scope

strategy

top_k

context_expansion

reranker
```

---

# MemoryPlan

## Purpose

Defines which memories should be retrieved for the current request.

The Memory Service never decides which memories are required.

---

## Responsibilities

Determines whether to retrieve

- Session Memory
- Long-Term Memory
- User Preferences

---

## Structure

```
MemoryPlan

retrieve_session

retrieve_long_term

retrieve_preferences
```

---

# GenerationPlan

## Purpose

Defines how response generation should be performed.

Generation Service executes the plan.

---

## Responsibilities

Defines

- Provider
- Model
- Streaming Mode

Future versions may extend this contract with retry policies and fallback strategies.

---

## Structure

```
GenerationPlan

provider

model

streaming
```

---

# KnowledgeResult

## Purpose

Represents the output produced by the Knowledge Service.

Returning a structured result instead of raw chunks allows the service to evolve without changing its interface.

---

## Responsibilities

Contains

- Retrieval Status
- Retrieved Context
- Retrieval Metadata

---

## Structure

```
KnowledgeResult

status

chunks

metadata
```

Example Status Values

- SUCCESS
- NO_EVIDENCE

Future versions may include retrieval confidence and diagnostics.

---

# MemoryResult

## Purpose

Represents memory retrieved by the Memory Service.

Internal structures such as Working Memory remain private to the Memory Service.

---

## Responsibilities

Contains

- Session Memory
- Long-Term Memory

---

## Structure

```
MemoryResult

session_memory

long_term_memory
```

---

# GenerationResult

## Purpose

Represents the final business output produced by the Generation Service.

Consumers of this contract should never depend on provider-specific responses.

---

## Responsibilities

Contains

- Final Response
- Source Citations
- Confidence Indicator

---

## Structure

```
GenerationResult

response

citations

confidence
```

---

# Why Explicit Contracts?

Without contracts, services gradually become tightly coupled through large parameter lists.

Example

```
knowledge_service.retrieve(
    query,
    strategy,
    top_k,
    reranker,
    workspace,
    ...
)
```

As the system evolves, function signatures continuously grow.

Instead, Atlas communicates using a single contract.

```
knowledge_service.execute(retrieval_plan)
```

The service only needs to understand the Retrieval Plan.

Future additions require changes only to the contract rather than every function call.

---

# Benefits

Using explicit contracts provides several architectural advantages.

- Clear separation between planning and execution.
- Loose coupling between services.
- Easier maintenance and extensibility.
- Stable service interfaces.
- Simplified testing through contract-based mocks.
- Easier future expansion without changing service APIs.

---

# Version 1 Scope

Version 1 intentionally defines only the minimum contracts required by the architecture.

Included

- ExecutionPlan
- RetrievalPlan
- MemoryPlan
- GenerationPlan
- KnowledgeResult
- MemoryResult
- GenerationResult

Detailed implementation (Python dataclasses, enums, validation, serialization, etc.) will be designed during the implementation phase.