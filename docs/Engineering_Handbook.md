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

---

# Engineering Principle 06

## Planning Before Execution

Every user request should first be converted into an Execution Plan before any component begins processing.

The planner decides:

- What needs to happen
- Which services are required
- Which retrieval strategy to use
- Which memories are required
- Which model should be used

Execution components should never make planning decisions.

---

# Engineering Principle 07

## Single Responsibility Across Layers

Every architectural component should own exactly one responsibility.

Examples:

- Request Orchestrator → Planning
- Knowledge Service → Knowledge operations
- Memory Service → Memory operations
- Prompt Builder → Prompt construction
- Generation Service → LLM invocation

Responsibilities should never overlap.

---

# Engineering Principle 08

## Services Own Capabilities

Business capabilities should be exposed through Services.

Services own their internal pipelines.

The Request Orchestrator communicates only with Services and never with internal pipeline components.

This keeps domain boundaries clean and reduces coupling.

---

# Engineering Principle 09

## Pipelines Execute, Services Coordinate

A Service owns a business capability.

A Pipeline defines how work flows inside that capability.

Example:

Knowledge Service

↓

Retrieval Pipeline

↓

Hybrid Search

↓

Reranker

↓

Context Expansion

Pipelines should never become public APIs.

---

# Engineering Principle 10

## Reflection Before Persistence

Long-term learner memory should never be updated directly from conversations.

Conversation

↓

Working Memory

↓

Reflection Engine

↓

Memory Consolidator

↓

Long-Term Memory

Reflection separates temporary observations from durable learner knowledge.

---

# Engineering Principle 11

## Preserve Working Memory Until Consolidation

Working Memory acts as temporary learner state.

It should remain available until Reflection and Memory Consolidation successfully complete.

Temporary observations should never directly overwrite long-term memory.

---

# Engineering Principle 12

## Prompt Construction Is Its Own Responsibility

Prompt engineering should remain independent from model invocation.

Prompt Builder owns:

- Context assembly
- Prompt templates
- Prompt ordering
- Token budgeting

Generation Service owns:

- Provider invocation
- Streaming
- Response generation

Separating these responsibilities allows future context sources to be integrated without modifying Generation.

---

# Engineering Principle 13

## Background Processes Must Not Affect User Requests

Operations such as:

- Reflection
- Memory Consolidation
- Evaluation
- Analytics
- Logging

must execute independently of the user request lifecycle.

A failure in any background component should never invalidate a successfully completed user request.

---

# Engineering Principle 14

## Observe Everything, Interfere With Nothing

The AI Operations Pipeline exists to observe system behaviour rather than participate in request execution.

Examples include:

- Latency monitoring
- Cost tracking
- Evaluation
- Logging
- Analytics
- Observability

Operational components should consume events rather than influence request execution.

---

# Engineering Principle 15

## Version First, Optimization Later

Architecture Version 1 exists to validate the core design.

Features that improve scalability, resiliency or user experience should only be introduced after the architecture has been validated.

Avoid optimizing hypothetical problems.

---

# Engineering Principle 16

## Validate Policies Using Evidence

When multiple valid implementation strategies exist, prefer the simplest correct implementation.

Collect observations during testing.

Refine policies using empirical evidence rather than assumptions.

Examples include:

- Retrieval thresholds
- Reflection frequency
- Memory extraction policies
- Chunk limits

---

# Engineering Principle 17

## Separate Architecture From Product Features

Architecture defines system structure.

Product features define user experience.

A desirable UX improvement should not automatically become an architectural requirement.

If a feature does not help validate Version 1, move it to the Future Architecture Decisions backlog.

---

# Engineering Principle 18

## Design For Extension, Not Prediction

Atlas should remain open for future capabilities without requiring architectural redesign.

Examples include:

- Additional knowledge sources
- New LLM providers
- MCP tools
- Agent workflows
- Web search
- OCR
- Images

Future capabilities should integrate by adding new components rather than modifying existing responsibilities.

---

# Engineering Principle 19

## Explicit Contracts Over Implicit Communication

Components should communicate using well-defined contracts rather than loosely structured parameters.

Examples:

- ExecutionPlan
- RetrievalPlan
- MemoryPlan
- GenerationPlan

Explicit contracts improve readability, maintainability and future extensibility.

---

# Engineering Principle 20

## Keep Domain Boundaries Strong

Services should never communicate directly with one another.

All cross-domain coordination must occur through the Request Orchestrator.

This preserves loose coupling, independent evolution of services and clear ownership of business capabilities.