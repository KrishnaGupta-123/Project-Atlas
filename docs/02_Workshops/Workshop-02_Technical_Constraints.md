# Project Atlas

# Design Workshop 02 – Technical Constraints (Part 1)

**Status:** ✅ Approved

**Version:** 1.0

---

# Purpose

This workshop establishes the technical constraints governing the AI execution pipeline of Project Atlas.

The objective is to design a production-grade, provider-independent, extensible AI architecture rather than a tutorial-style RAG chatbot.

The decisions documented here intentionally favor long-term maintainability, modularity, and scalability over short-term implementation simplicity.

---

# Architecture Philosophy

The AI system should not be tightly coupled to any individual provider, framework, or storage technology.

Instead, every infrastructure dependency should be accessed through a stable abstraction layer.

This enables Project Atlas to evolve without requiring significant architectural changes.

---

# Technical Constraints

---

# 1. LLM Strategy

## Decision

Project Atlas shall support multiple LLM providers through a provider abstraction layer.

The remainder of the system must never communicate directly with provider-specific APIs.

---

## Rationale

Provider abstraction offers several advantages:

* Prevents vendor lock-in.
* Simplifies switching providers.
* Allows benchmarking across providers.
* Supports future self-hosted models.
* Isolates provider-specific implementation details.

Business logic should depend only on an abstract LLM interface.

---

## Architectural Principle

> Business logic must never depend on a specific LLM provider.

---

# 2. Model Specialization

## Decision

Different AI tasks should use different language models whenever appropriate.

---

## Rationale

Different tasks require different reasoning capabilities.

Examples include:

* Query rewriting
* Metadata extraction
* Summarization
* Comparative reasoning
* Revision note generation

Using the smallest capable model improves:

* Latency
* Cost
* Throughput
* Scalability

---

## Architectural Principle

> Use the right model for the right task.

---

# 3. Task Routing

## Decision

Model selection shall depend on the detected learning action rather than using a single model for every request.

---

## Example

| Learning Action | Model Characteristics |
| --------------- | --------------------- |
| Query Rewriting | Small, Fast           |
| Summarization   | Medium Reasoning      |
| Explanation     | Strong Reasoning      |
| Comparison      | Strong Reasoning      |
| Revision Notes  | Medium Reasoning      |

---

# 4. Embedding Strategy

## Decision

Project Atlas shall support multiple embedding providers through an abstraction layer.

Each vector index must use a single embedding model consistently.

Embedding models should never be mixed within the same vector space.

---

## Rationale

Embedding providers may change over time.

Provider abstraction enables migration without modifying the remainder of the architecture.

---

# 5. Embedding Reuse

## Decision

Previously processed public resources shall reuse existing embeddings.

Embeddings should never be regenerated unnecessarily.

---

## Identification Strategy

Every processed resource should store:

Primary Identifier

* Video ID

Change Detection

* Transcript Hash

---

## Rationale

Video ID uniquely identifies the YouTube resource.

Transcript Hash enables future detection of transcript modifications.

---

# Version 1 Constraint

Automatic transcript synchronization is intentionally excluded from Version 1.

Atlas assumes transcripts remain stable after ingestion.

---

# 6. Vector Store Abstraction

## Decision

Embedding pipelines shall communicate only with a Vector Store Interface.

They must never depend directly on Chroma, Qdrant, Pinecone, pgvector, or any specific implementation.

---

## Rationale

Storage technologies should remain replaceable without affecting business logic.

---

# 7. Canonical Document Model

## Decision

Every knowledge source must be transformed into a generic Document representation before entering downstream AI pipelines.

---

## Supported Future Sources

* YouTube
* PDFs
* Websites
* Documentation
* Markdown
* Personal Notes

---

## Architectural Principle

> Downstream pipelines should process Documents, not source-specific formats.

---

# 8. Document Normalization Pipeline

Every knowledge source should pass through a normalization stage before chunking.

Conceptually:

Raw Source

↓

Normalization

↓

Document

↓

Chunking

↓

Embedding

↓

Vector Store

---

## Benefits

* Uniform processing
* Source independence
* Reusable ingestion pipeline
* Easier maintenance

---

# 9. Chunking Strategy

## Decision

Chunking should be implemented as an independent component.

Chunking logic must not exist inside ingestion modules.

---

## Rationale

Chunking is a reusable concern independent of knowledge source.

Separating responsibilities improves maintainability.

---

# 10. Source-Aware Chunking

## Decision

Different document types require different chunking strategies.

Examples:

* Transcript Chunker
* PDF Chunker
* Website Chunker
* Markdown Chunker

---

## Architectural Pattern

Strategy Pattern

---

## Rationale

Different document structures require different semantic boundaries.

Using one universal chunking strategy would reduce retrieval quality.

---

# 11. Metadata

Each chunk should preserve metadata including:

* Video ID
* Video Title
* Playlist ID
* Start Timestamp
* End Timestamp
* Chunk Index
* Source Type
* Transcript Hash
* Language
* Channel Name

---

## Rationale

Rich metadata improves:

* Source citations
* Filtering
* Retrieval
* Explainability
* Future feature development

---

# Retrieval Architecture

---

# Philosophy

Retrieval is not a single algorithm.

It is a configurable pipeline whose behavior depends on the user's learning objective.

---

# Retrieval Pipeline

Instead of:

Retriever

↓

LLM

Project Atlas uses:

Request Orchestrator

↓

Retrieval Pipeline

↓

LLM

---

# Default Retrieval Strategy

Baseline retrieval:

Hybrid Search

Combining:

* Semantic Search
* Keyword Search

---

## Rationale

Hybrid retrieval improves both semantic understanding and exact keyword matching.

---

# Task-Aware Retrieval

Different learning actions require different retrieval pipelines.

| Learning Action | Retrieval Pipeline                                 |
| --------------- | -------------------------------------------------- |
| Summarization   | Hybrid → MMR                                       |
| Explanation     | Hybrid → Reranker                                  |
| Comparison      | Hybrid → Per-Resource Retrieval → Merge → Reranker |
| Revision Notes  | Hybrid → MMR                                       |
| Topic Search    | Hybrid → Context Expansion                         |

---

# Retrieval Scope

Retrieval scope depends on the learning action.

Examples:

Explanation

↓

Global Workspace Retrieval

Comparison

↓

Per-Resource Retrieval

Playlist Summary

↓

Global Playlist Retrieval

---

## Rationale

Different learning tasks require different contextual views of the workspace.

---

# Context Expansion

## Decision

Context expansion should be configurable rather than always enabled.

---

## Philosophy

Neighboring chunks often contain essential contextual information.

However, expanding every retrieved chunk increases prompt size unnecessarily.

The Request Orchestrator should determine when expansion is appropriate.

---

## Recommended Usage

| Learning Action | Context Expansion |
| --------------- | ----------------- |
| Explanation     | Yes               |
| Topic Search    | Yes               |
| Comparison      | Optional          |
| Revision Notes  | No                |
| Summarization   | No                |

---

# Dynamic Retrieval

## Decision

Retrieval parameters should depend on the detected learning action.

Examples include:

* Number of chunks
* Retrieval strategy
* Retrieval scope
* Context expansion
* Reranker selection

---

## Architectural Principle

Retrieval should adapt to the learning objective rather than applying identical settings to every request.

---

# Retrieval Failure Policy

## Decision

Atlas should never hallucinate when sufficient evidence cannot be found.

---

## Response Policy

Preferred response:

> "I couldn't find enough evidence in the selected workspace to answer confidently."

Future versions may additionally offer:

> "Would you like me to search trusted external sources?"

---

## Product Principle Alignment

This decision directly supports:

**Build Trust**

---

# Core Component Discovered

## Request Orchestrator

This workshop identified the Request Orchestrator as the central decision-making component of Project Atlas.

Responsibilities include:

* Learning Action Classification
* Retrieval Strategy Selection
* Retrieval Scope Selection
* Dynamic Chunk Count
* Context Expansion Decisions
* Reranker Selection
* Prompt Selection
* LLM Selection

The Request Orchestrator coordinates execution but performs none of these operations itself.

---

# Architectural Principles Established

Throughout this workshop, several core engineering principles emerged.

### Provider Independence

Business logic depends on interfaces rather than implementations.

---

### Canonical Data Model

All knowledge sources become Documents before entering AI pipelines.

---

### Separation of Responsibilities

Normalization, chunking, embedding, retrieval, and generation remain independent concerns.

---

### Task-Aware Execution

System behavior is determined by the user's learning objective.

---

### Dynamic Pipelines

Execution pipelines are composed dynamically rather than remaining static.

---

### Trust Before Coverage

The system should acknowledge insufficient evidence instead of generating unsupported answers.

---

# Design Decisions Summary

| Decision                       | Status |
| ------------------------------ | ------ |
| LLM Provider Abstraction       | ✅      |
| Model Specialization           | ✅      |
| Task Routing                   | ✅      |
| Embedding Provider Abstraction | ✅      |
| Embedding Reuse                | ✅      |
| Vector Store Interface         | ✅      |
| Canonical Document Model       | ✅      |
| Document Normalization         | ✅      |
| Independent Chunking Component | ✅      |
| Strategy-Based Chunking        | ✅      |
| Rich Metadata                  | ✅      |
| Hybrid Search Baseline         | ✅      |
| Task-Aware Retrieval           | ✅      |
| Retrieval Scope Selection      | ✅      |
| Context Expansion              | ✅      |
| Dynamic Retrieval              | ✅      |
| Retrieval Failure Policy       | ✅      |
| Request Orchestrator           | ✅      |

---

# Current Project Status

## Completed

* Vision
* Problem Statement
* Objectives
* Product Philosophy
* Product Principles
* Version 1 Scope
* Product Constraints
* Technical Constraints (Part 1)
* Retrieval Architecture

---

# Next Workshop

**Memory Architecture**

Topics to be covered:

* Session Memory
* Workspace Memory
* User Memory
* Knowledge Memory
* Memory Manager
* Memory Retrieval
* Memory Consolidation
* Memory Lifecycle
