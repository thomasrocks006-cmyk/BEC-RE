# Architecture Decision Log (ADL)

**Status:** CANONICAL RECORD
**Purpose:** Document all significant architecture decisions.

---

## ADR Template

```markdown
## ADR-NNN: [Title]

**Status:** [PROPOSED | ACCEPTED | DEPRECATED | SUPERSEDED]
**Date:** YYYY-MM-DD
**Stage:** S<N>

### Context

[What is the issue motivating this decision?]

### Decision

[What is the change we're making?]

### Rationale

[Why this decision over alternatives?]

### Consequences

**Positive:**
- [Benefit 1]
- [Benefit 2]

**Negative:**
- [Tradeoff 1]
- [Tradeoff 2]

### Alternatives Considered

1. **[Alternative 1]:** [Why rejected]
2. **[Alternative 2]:** [Why rejected]
```

---

## ADR-001: Use Layered Architecture

**Status:** ACCEPTED
**Date:** [TBD]
**Stage:** S0

### Context

Need clear separation of concerns to prevent "spaghetti code" where everything depends on everything else.

### Decision

Enforce strict layered architecture:

```
core → simulation → market → agent → decision → integration
```

Dependencies flow in one direction only (no cycles).

### Rationale

- **Prevents contamination:** Lower layers cannot depend on higher layers
- **Enables testing:** Each layer testable in isolation
- **Supports staged development:** Build bottom-up with clear boundaries

### Consequences

**Positive:**
- Clear module boundaries
- Testability improved
- Circular dependencies impossible

**Negative:**
- May require awkward abstractions to avoid upward dependencies
- Adds overhead to enforce via architecture checks

### Alternatives Considered

1. **Flat structure:** All modules at same level → Rejected (no boundary enforcement)
2. **Microservices:** Separate processes → Rejected (overkill for early stages)

---

## ADR-002: Use DuckDB for State Ledger

**Status:** ACCEPTED
**Date:** [TBD]
**Stage:** S1

### Context

Need persistent storage for append-only state ledger.

### Decision

Use DuckDB embedded database for state ledger storage.

### Rationale

- **Lightweight:** Embedded, no separate server process
- **SQL-compatible:** Familiar query interface
- **Columnar:** Efficient for analytical queries (state history analysis)
- **Append-only friendly:** Optimized for write-heavy workloads

### Consequences

**Positive:**
- No operational overhead (no server to manage)
- Fast analytical queries
- Easy to integrate with Python

**Negative:**
- Less mature than PostgreSQL
- Limited operational tooling

### Alternatives Considered

1. **SQLite:** Too row-oriented, poor analytical performance → Rejected
2. **PostgreSQL:** Requires separate server process → Rejected (overkill)
3. **Custom file format:** Too much work to implement correctly → Rejected

---

## ADR-003: Deterministic Time via Simulation Clock

**Status:** ACCEPTED
**Date:** [TBD]
**Stage:** S1

### Context

Need reproducible simulation runs for debugging and testing.

### Decision

All time operations use `SimulationTime` clock, never system time.

### Rationale

- **Determinism:** Same seed → same results
- **Inspectability:** Time can be frozen, advanced, rewound
- **Testability:** Time-dependent logic is testable

### Consequences

**Positive:**
- Fully deterministic simulations
- Time-travel debugging possible
- Tests are fast (no waiting for real time)

**Negative:**
- Cannot integrate with real-world time sources (deferred to post-S6)

### Alternatives Considered

1. **System time:** Non-deterministic → Rejected
2. **Hybrid:** Simulation time + wall clock → Rejected (complexity)

---

## ADR-004: Immutable State Snapshots (COW)

**Status:** ACCEPTED
**Date:** [TBD]
**Stage:** S1

### Context

Need reliable state snapshots for time-travel debugging and reproducibility.

### Decision

State snapshots use copy-on-write semantics. Once created, snapshots are immutable.

### Rationale

- **Prevents bugs:** No accidental snapshot mutations
- **Enables time-travel:** Safe to replay from any snapshot
- **Supports testing:** Snapshots are referentially transparent

### Consequences

**Positive:**
- Snapshot integrity guaranteed
- Time-travel debugging safe
- Easier to reason about state

**Negative:**
- Memory overhead for large state trees
- May need lazy copying for performance

### Alternatives Considered

1. **Mutable snapshots:** Too error-prone → Rejected
2. **Deep copy on read:** Too slow → Rejected

---

## ADR-005: Pytest + Hypothesis for Testing

**Status:** ACCEPTED
**Date:** [TBD]
**Stage:** S0

### Context

Need standardized testing framework and property-based testing.

### Decision

Use pytest for test execution, hypothesis for property-based tests.

### Rationale

- **Industry standard:** Pytest is widely used in Python ecosystem
- **Property testing:** Hypothesis discovers edge cases
- **Good marker support:** Pytest markers enable selective test runs

### Consequences

**Positive:**
- Familiar to Python developers
- Rich plugin ecosystem
- Property tests catch edge cases

**Negative:**
- Hypothesis tests can be slower
- Learning curve for property-based testing

### Alternatives Considered

1. **unittest:** Less feature-rich → Rejected
2. **nose2:** Less maintained → Rejected

---

## ADR-006: Ruff for Linting and Formatting

**Status:** ACCEPTED
**Date:** [TBD]
**Stage:** S0

### Context

Need consistent code style and fast linting.

### Decision

Use Ruff for both linting and formatting (replace black + flake8 + isort).

### Rationale

- **Fast:** Written in Rust, orders of magnitude faster
- **All-in-one:** Linting + formatting in one tool
- **Actively maintained:** Growing adoption in Python community

### Consequences

**Positive:**
- Faster CI builds
- One tool instead of three
- Good VS Code integration

**Negative:**
- Newer tool, less mature than black/flake8

### Alternatives Considered

1. **black + flake8 + isort:** Too slow, too many tools → Rejected
2. **pylint:** Slower than Ruff → Rejected

---

## ADR-007: Strict Mypy Typing

**Status:** ACCEPTED
**Date:** [TBD]
**Stage:** S0

### Context

Need type safety to prevent runtime errors.

### Decision

Enforce strict mypy type checking (no implicit Any, strict equality, etc.).

### Rationale

- **Catches bugs early:** Type errors at compile time
- **Documentation:** Types serve as inline documentation
- **Refactoring safety:** Type checker validates changes

### Consequences

**Positive:**
- Fewer runtime errors
- Safer refactoring
- Better IDE support

**Negative:**
- More verbose code
- Initial learning curve

### Alternatives Considered

1. **No type checking:** Too error-prone → Rejected
2. **Gradual typing:** Too permissive → Rejected (strict from start)

---

## ADR-008: Evidence-Based Readiness Model

**Status:** ACCEPTED
**Date:** [TBD]
**Stage:** S5

### Context

Need to prevent agents from taking actions beyond their demonstrated competence.

### Decision

Readiness bands (LOW/MED/HIGH) assigned based on scoring evidence. Envelope enforcer blocks unauthorized actions.

### Rationale

- **Safety:** Agents graduate from simple to complex tasks
- **Auditability:** Evidence chain is traceable
- **Inspectability:** Scoring logic is transparent

### Consequences

**Positive:**
- Agents cannot "fail upward"
- All capability claims are backed by evidence
- System administrators can audit readiness logic

**Negative:**
- Adds complexity to decision flow
- Requires careful evidence tracking

### Alternatives Considered

1. **Heuristic-based levels:** Arbitrary thresholds → Rejected (not evidence-based)
2. **No envelope enforcement:** Unsafe → Rejected (violates core principles)

---

## Version History

| Date | ADR | Notes |
|------|-----|-------|
| [TBD] | ADR-001 to ADR-008 | Initial architecture decisions |
