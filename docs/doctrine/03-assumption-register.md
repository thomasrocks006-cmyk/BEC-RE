# Assumption Register

**Status:** CANONICAL RECORD
**Purpose:** Document all technical and domain assumptions.

---

## General Assumptions

### A01: Python 3.12 Runtime

**Assumption:** All code runs on Python 3.12+

**Rationale:** Need modern type hints, pattern matching, and performance improvements.

**Risk:** Limiting deployment targets to Python 3.12+ environments only.

**Validation:** CI enforces Python 3.12 in all workflows.

**Status:** ACTIVE

---

### A02: Deterministic Simulation

**Assumption:** All simulation behavior must be reproducible from seed.

**Rationale:** Inspectability and debugging require determinism.

**Risk:** Limits integration with truly random external systems.

**Validation:** Random-order tests, reproducibility checks in stage gates.

**Status:** ACTIVE

---

### A03: Single-Tenant Execution

**Assumption:** Simulations run in isolated processes (no multi-tenancy yet).

**Rationale:** Simplifies state management and reduces complexity in early stages.

**Risk:** Future cloud deployment may require significant refactoring.

**Validation:** No shared state between test runs.

**Status:** ACTIVE (defer multi-tenancy to post-S6)

---

## Domain Assumptions

### A04: Simplified Market Mechanics

**Assumption:** Market clearing uses deterministic matching (no auction dynamics in S3).

**Rationale:** Reduces complexity for initial implementation.

**Risk:** May not reflect real-world market behavior.

**Validation:** Walkthrough evidence with simple offer/acceptance flows.

**Status:** ACTIVE (defer auctions to post-S6)

---

### A05: No Learning/Adaptation in S4

**Assumption:** Agents use static decision templates (no ML training).

**Rationale:** Focus on inspectable, deterministic reasoning first.

**Risk:** Limits agent sophistication.

**Validation:** Agent decisions are fully traceable.

**Status:** ACTIVE (defer learning to post-S6)

---

### A06: Evidence is Simulation-Only

**Assumption:** Readiness engine scores based only on in-simulation performance.

**Rationale:** No external data sources in early stages.

**Risk:** Agents cannot leverage real-world knowledge.

**Validation:** No http/API calls in scoring logic.

**Status:** ACTIVE (defer external data to post-S6)

---

## Architecture Assumptions

### A07: Layered Architecture

**Assumption:** Strict layer boundaries: `core` → `simulation` → `market` → `agent` → `decision` → `integration`

**Rationale:** Prevents contamination and enforces separation of concerns.

**Risk:** May require awkward abstractions to avoid circular dependencies.

**Validation:** `scripts/architecture_check.py` enforces layer boundaries.

**Status:** ACTIVE

---

### A08: Schema Versioning

**Assumption:** All state schemas are versioned and evolvable.

**Rationale:** Future-proofs against breaking changes.

**Risk:** Adds complexity to serialization/deserialization.

**Validation:** Schema version checks in S1 stage gates.

**Status:** ACTIVE

---

### A09: COW State Snapshots

**Assumption:** State snapshots use copy-on-write semantics (immutable after creation).

**Rationale:** Prevents accidental mutations and supports time-travel debugging.

**Risk:** May have memory overhead for large state trees.

**Validation:** Snapshot immutability tests in S1.

**Status:** ACTIVE

---

## Testing Assumptions

### A10: Pytest Framework

**Assumption:** All tests use pytest with markers (`@pytest.mark.unit`, etc.).

**Rationale:** Standardize on widely-used testing framework.

**Risk:** None (pytest is industry standard).

**Validation:** CI runs pytest for all test execution.

**Status:** ACTIVE

---

### A11: Hypothesis for Property Testing

**Assumption:** Property-based tests use hypothesis library.

**Rationale:** Discover edge cases beyond manual test cases.

**Risk:** May be slower than traditional unit tests.

**Validation:** Property tests in S1-S6 as appropriate.

**Status:** ACTIVE

---

### A12: Freezegun for Time Mocking

**Assumption:** Time-dependent tests use freezegun to control time.

**Rationale:** Ensures determinism in time-based logic.

**Risk:** None (freezegun is well-tested).

**Validation:** All time-based tests use `@freeze_time` decorator.

**Status:** ACTIVE

---

## Dependency Assumptions

### A13: Minimal Runtime Dependencies

**Assumption:** Core system uses minimal external dependencies (pydantic, duckdb, typer, rich, structlog).

**Rationale:** Reduce supply chain risk and maintenance burden.

**Risk:** May need to implement features that exist in other libraries.

**Validation:** Dependency audit in CI/CD.

**Status:** ACTIVE

---

### A14: DuckDB for State Storage

**Assumption:** State ledger uses DuckDB for append-only storage.

**Rationale:** Lightweight, embedded, SQL-compatible, columnar.

**Risk:** Limited operational tooling compared to PostgreSQL.

**Validation:** S1 state ledger tests.

**Status:** ACTIVE

---

## Deferred Assumptions

### D01: Multi-Tenant Isolation

**Status:** DEFERRED (post-S6)
**Reason:** Adds complexity not needed for early validation.

---

### D02: Real-Time External Data

**Status:** DEFERRED (post-S6)
**Reason:** Focus on simulation-native evidence first.

---

### D03: Cloud Deployment

**Status:** DEFERRED (post-S6)
**Reason:** Local execution sufficient for development.

---

## Assumption Review Process

Assumptions should be reviewed:

- **Per stage:** Before stage completion
- **Per quarter:** For long-running projects
- **On red flags:** When assumptions are violated or questioned

---

## Version History

| Date | Change | Notes |
|------|--------|-------|
| [TBD] | Initial assumptions | Bootstrap assumptions for S0-S1 |
