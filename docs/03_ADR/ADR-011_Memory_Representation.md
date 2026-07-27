# ADR-011: Structured Memory Representation

**Status:** Accepted

**Date:** July 2026

---

# Context

Raw conversation history is poorly suited for long-term personalization.

Conversation contains:

* Greetings
* Small talk
* Temporary context
* Repeated information
* Noise

Long-term memory should instead represent stable learner knowledge.

---

# Decision

Persistent memory shall be stored as structured semantic knowledge rather than raw conversations.

Conversation history remains part of Session Memory only.

Long-Term Memory stores structured facts.

---

# Initial Memory Categories

## Preferences

Examples

* Explanation Style
* Visual Learning
* Preferred Language

---

## Learning Style

Examples

* Analogies
* Step-by-Step
* Mathematical Reasoning

---

## Goals

Examples

* Become AI Engineer
* Prepare for Placements
* Learn LangGraph

---

## Constraints

Examples

* Study Time
* Available Hardware
* Budget Constraints

---

## Strengths

Examples

* Python
* Machine Learning
* SQL

---

## Weak Areas

Examples

* Dynamic Programming
* Attention Mechanism

---

## Progress

Examples

* Completed Transformer Playlist
* Mastered Recursion

---

## Projects

Examples

* Project Atlas
* Smart Document Scanner

---

# Memory Schema

Every memory should contain:

* Memory ID
* Category
* Key
* Value
* Confidence
* Source
* Created At
* Updated At
* Last Confirmed
* Status

Additional metadata may be introduced in future versions.

---

# Consequences

## Positive

* Compact memory
* Efficient retrieval
* Easier updates
* Better personalization
* Structured reasoning

---

## Negative

* Requires schema evolution over time
* Reflection output must conform to the schema

---

# Alternatives Considered

## Store Conversation History

Rejected.

Conversation is useful for short-term context but unsuitable for long-term personalization.

---

# Impact

Affected Components

* Reflection Engine
* Memory Consolidator
* Memory Retrieval
* Prompt Builder

---

# Related ADRs

* ADR-007 Working Memory
* ADR-008 Reflection Engine
* ADR-009 Memory Consolidation

---

# Lessons Learned

Long-term personalization should be based on structured learner knowledge rather than conversational history.

A stable schema enables scalable memory management and consistent retrieval.
