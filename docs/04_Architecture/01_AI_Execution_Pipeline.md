# AI_Execution_Pipeline.md

# AI Execution Pipeline

**Version:** Architecture V1

---

# Overview

Project Atlas processes every request through a planning-and-execution architecture.

The Request Orchestrator is responsible for planning execution.

Specialized pipelines perform execution.

---

# High-Level Pipeline

```text
User Request
      │
      ▼
Request Orchestrator
      │
      ├──────────────┐
      ▼              ▼
Knowledge Plan   Memory Plan
      │              │
      ▼              ▼
Knowledge       Memory Retrieval
Retrieval            │
Pipeline             │
      └──────┬───────┘
             ▼
        Prompt Builder
             ▼
        Generation
          Pipeline
             ▼
             LLM
             ▼
         Response
```

---

# Responsibilities

## Request Orchestrator

Responsible for

* Learning Action Classification
* Retrieval Strategy
* Retrieval Scope
* Chunk Count
* Context Expansion
* Memory Planning
* Prompt Selection
* Model Selection

The Request Orchestrator performs planning only.

---

## Knowledge Retrieval Pipeline

Possible stages

* Hybrid Search
* MMR
* Per Resource Retrieval
* Merge
* Context Expansion
* Reranker

Pipeline composition depends on the learning action.

---

## Memory Retrieval

Executes the Memory Plan.

Retrieves only requested memory categories.

No reasoning occurs inside this component.

---

## Prompt Builder

Combines

* Retrieved Knowledge
* Retrieved Memory
* System Instructions
* User Request

into a single prompt.

---

## Generation Pipeline

Responsible for

* Prompt Formatting
* Model Invocation
* Streaming
* Response Formatting

---

# Background Processes

Background execution includes

* Reflection
* Memory Consolidation
* Evaluation (Future)
* Analytics (Future)

These processes never block user responses.

---

# Architectural Principle

Planning and execution remain independent concerns throughout Atlas.
