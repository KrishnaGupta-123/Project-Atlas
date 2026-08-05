# Future Architecture Decisions

This document captures architectural ideas intentionally postponed
from Version 1.

These are not missing features.

They are conscious decisions made to keep Version 1 focused on validating
the core architecture.

---

## FAD-001
### Progressive Workspace Availability

Status

Backlog (Version 2)

Allow users to interact with already processed resources while the remaining
knowledge continues ingesting.

Reason postponed

Adds significant orchestration and UX complexity.

---

## FAD-002
### NotebookLM-style Workspace Selection

Status

Version 2

Allow users to build logical workspaces from selected resources.

Reason postponed

Current Version 1 validates retrieval and orchestration.

---

## FAD-003
### Provider Failover

Status

Version 2

Generation Service retries failed providers
and automatically switches to backup providers.

Reason postponed

Current provider abstraction already supports future extension.

---

## FAD-004
### Retrieval Quality Threshold

Status

To be decided after Version 1 testing.

Reason

No empirical evidence currently exists to justify
a minimum evidence threshold.

Decision will be based on observed retrieval quality.

---

## FAD-005
### Reflection Retry Policy

Status

Version 2

Automatically retry failed reflection jobs.

Reason postponed

Current architecture isolates failure correctly.