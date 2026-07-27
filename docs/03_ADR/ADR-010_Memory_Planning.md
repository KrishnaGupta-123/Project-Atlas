# ADR-010: Memory Planning

**Status:** Accepted

**Date:** July 2026

---

# Context

Retrieving every available memory for every request increases:

* Latency
* Prompt size
* Token usage
* Irrelevant context

Different user requests require different kinds of memory.

For example:

* A follow-up explanation may require Session Memory.
* Personalized teaching requires User Preferences.
* A comparison request may not require any user memory.

---

# Decision

Memory retrieval shall be planned by the **Request Orchestrator** before execution begins.

The Request Orchestrator decides:

* Which memory layers are required.
* What categories of memory are relevant.
* Whether memory retrieval is necessary at all.

Memory Retrieval executes the plan but never decides it.

---

# Memory Planning Example

User Request

> Explain Attention again.

Execution Plan

```yaml
memory:
  session:
    enabled: true

  user_preferences:
    enabled: true
    fields:
      - explanation_style

  workspace:
    enabled: true

  weak_areas:
    enabled: true

  goals:
    enabled: false
```

The Memory Retrieval component executes this plan without additional reasoning.

---

# Responsibilities

## Request Orchestrator

Determines:

* Whether memory is needed.
* Which memory layers to retrieve.
* Which categories should be included.

---

## Memory Retrieval

Executes the retrieval plan.

Does not perform reasoning.

---

# Consequences

## Positive

* Lower latency
* Smaller prompts
* Reduced unnecessary retrieval
* Centralized execution planning

---

## Negative

* Increased responsibility for the Request Orchestrator

---

# Alternatives Considered

## Retrieve All Memory

Rejected.

Blindly retrieving every memory increases cost and reduces response quality.

---

# Impact

Affected Components

* Request Orchestrator
* Memory Retrieval
* Prompt Builder

---

# Related ADRs

* ADR-001 Request Orchestrator
* ADR-006 Multi-Layer Memory

---

# Lessons Learned

Planning should always precede execution.

Retrieval components should execute plans rather than create them.
