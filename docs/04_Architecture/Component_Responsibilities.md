# Component_Responsibilities.md

# Component Responsibilities

This document defines the primary responsibility of every major component within Project Atlas.

Each component should have a single clearly defined purpose.

---

# Request Orchestrator

Primary Responsibility

Plan execution.

Owns

* Learning Action Detection
* Execution Planning
* Memory Planning
* Retrieval Planning
* Model Selection

Does Not Own

* Retrieval
* Memory Storage
* Prompt Construction
* Generation

---

# Knowledge Retrieval Pipeline

Primary Responsibility

Retrieve relevant knowledge.

Owns

* Hybrid Search
* Retrieval Strategy
* Context Expansion
* Reranking

Does Not Own

* Model Selection
* Prompt Building

---

# Memory Retrieval

Primary Responsibility

Retrieve requested memory.

Owns

Execution of Memory Plans.

Does Not Own

* Planning
* Memory Updates
* Memory Reflection

---

# Session Memory

Primary Responsibility

Maintain conversational continuity.

---

# Working Memory

Primary Responsibility

Maintain temporary structured learner observations.

---

# Reflection Engine

Primary Responsibility

Analyze learning progression.

Produces

Reflection Reports.

Never modifies persistent memory.

---

# Memory Consolidator

Primary Responsibility

Maintain Long-Term Memory consistency.

Owns

* Merge
* Create
* Update
* Delete
* Ignore

Never performs reflection.

---

# Long-Term Memory

Primary Responsibility

Persist stable learner knowledge.

Never performs reasoning.

---

# Prompt Builder

Primary Responsibility

Assemble the final prompt.

Combines

* User Request
* Retrieved Knowledge
* Retrieved Memory
* Instructions

---

# Generation Pipeline

Primary Responsibility

Generate the response.

Owns

* Model Invocation
* Streaming
* Output Formatting

---

# Knowledge Repository

Primary Responsibility

Maintain processed shared knowledge.

Stores

* Documents
* Chunks
* Embeddings
* Metadata

Never stores user memory.

---

# Guiding Principle

Every component should answer one question:

> "If this component disappeared tomorrow, what single capability would Atlas lose?"

If the answer contains multiple unrelated responsibilities, the component should probably be decomposed further.

This document serves as the baseline responsibility model for Architecture Version 1 and will evolve as Atlas grows.
