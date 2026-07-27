# AI Execution Pipeline

## Core Components

Project Atlas consists of the following major AI components.

1. Request Orchestrator
2. Knowledge Workspace
3. Document Normalization Pipeline
4. Chunking Pipeline
5. Embedding Pipeline
6. Vector Store
7. Retrieval Pipeline
8. Memory Manager (Planned)
9. Generation Pipeline

---

## Request Orchestrator

### Responsibilities

- Learning Action Classification
- Retrieval Strategy Selection
- Retrieval Scope Selection
- Chunk Count Selection
- Context Expansion Selection
- Prompt Selection
- Model Selection

The Request Orchestrator coordinates execution but performs no AI task itself.

---

## Retrieval Pipeline

The Retrieval Pipeline is dynamically composed based on the detected learning action.

Possible stages include:

- Hybrid Search
- MMR
- Per-resource Retrieval
- Merge
- Context Expansion
- Reranker

Not every request passes through every stage.

---

## Design Principle

Execution pipelines should adapt to user intent rather than following a static workflow.