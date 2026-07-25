# ADR-004: Canonical Document Model

**Status:** Accepted

---

## Context

Future versions of Atlas will support multiple knowledge sources.

Examples:

- YouTube
- PDFs
- Websites
- Documentation

Each source has different internal representations.

---

## Decision

All knowledge sources shall be normalized into a common Document representation before entering downstream AI pipelines.

---

## Consequences

### Positive

- Reusable ingestion pipeline
- Cleaner architecture
- Easier source integration
- Reduced coupling

### Negative

- Additional normalization step

---

## Lessons Learned

Normalize early.

Reuse everywhere.