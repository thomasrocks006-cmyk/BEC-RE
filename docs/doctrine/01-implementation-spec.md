# Implementation Specification

**Status:** CANONICAL IMPLEMENTATION REFERENCE
**Purpose:** Define the exact technical implementation approach for BEC+RE.

---

## Overview

This document specifies how BEC+RE (Business Environment Compiler + Readiness Engine) is implemented across all stages. This is the bridge between the strategic roadmap and actual code.

---

## Core Architecture Principles

### 1. Layered Architecture (Enforced)

```
core (primitives, time, state, ledger)
  ↓
simulation (world, events, ticks)
  ↓
market (listings, offers, clearing)
  ↓
agent (decision engine, scoring)
  ↓
decision (readiness, envelope, evidence)
  ↓
integration (workflow replay, CLI, scenarios)
```

**Rules:**
- Dependencies flow downward only
- No circular dependencies
- Each layer exports clean interfaces
- Layer violations caught by `scripts/architecture_check.py`

### 2. Determinism Guarantees

**All simulation behavior must be reproducible from seed.**

Implementation:
- `SimulationTime` clock (never system time in core logic)
- Explicit seeded RNG (never unseeded random)
- Immutable state snapshots (copy-on-write semantics)
- Append-only state ledger

**Test requirement:** Same seed → same output every time

### 3. Schema Versioning

**All persisted schemas must be versioned.**

Implementation:
- Pydantic v2 models with version fields
- Schema evolution documented in migration notes
- Backward compatibility checked in tests
- Breaking changes require new version number

### 4. Evidence-Based Readiness (Stage 5+)

**No capability claims without provable evidence.**

Implementation:
- `ReadinessEngine` scores based on scoring history
- `ScoringEngine` traces to specific evidence artifacts
- `EnvelopeEnforcer` blocks actions outside readiness bands
- Audit trail captures all readiness decisions

---

## Module Structure

### Stage 1: Core Time & State System

**Location:** `src/bec/core/`

**Modules:**
- `simulation_time.py` - Time primitives and clock
- `state_snapshot.py` - Immutable state snapshots
- `state_ledger.py` - Append-only ledger with DuckDB backend
- `schema_version.py` - Schema versioning utilities

**Key Classes:**
- `SimulationTime(tick: int, epoch: datetime)` - Frozen time representation
- `StateSnapshot(data: dict, hash: str, version: str)` - Immutable state
- `StateLedger(db_path: Path)` - Persistent state history

### Stage 2: Simulation Framework

**Location:** `src/bec/simulation/`

**Modules:**
- `world.py` - Central coordinator
- `event_bus.py` - Event dispatch
- `simulation_runner.py` - Tick loop execution

**Key Classes:**
- `World(agents: list, markets: list, rules: dict)` - World state
- `EventBus(queue: PriorityQueue)` - Time-ordered events
- `SimulationRunner(world: World, ticks: int)` - Execution engine

### Stage 3: Market Mechanics

**Location:** `src/bec/market/`

**Modules:**
- `property_listing.py` - Listing lifecycle
- `offer.py` - Offer submission and matching
- `market_clearing.py` - Deterministic clearing rules

### Stage 4: Agent Intelligence

**Location:** `src/bec/agent/`

**Modules:**
- `decision_engine.py` - Decision logic
- `scorecard.py` - Transparent scoring
- `agent_archetypes.py` - Buyer, seller, investor templates

### Stage 5: Decision Scoring & Readiness

**Location:** `src/bec/decision/`

**Modules:**
- `readiness_engine.py` - Capability band assignment
- `scoring_engine.py` - Evidence → score mapping
- `envelope_enforcer.py` - Permission enforcement
- `audit_trail.py` - Readiness decision logging

### Stage 6: Workflow Replay & Integration

**Location:** `src/bec/integration/`

**Modules:**
- `workflow_replay.py` - Scenario execution
- `cli.py` - Command-line interface
- `scenario_loader.py` - YAML → scenario conversion

---

## Data Persistence

### State Ledger (DuckDB)

**Location:** `.bec-state/ledger.duckdb`

**Schema:**
```sql
CREATE TABLE state_snapshots (
    tick INTEGER NOT NULL,
    timestamp TIMESTAMP NOT NULL,
    snapshot_hash VARCHAR NOT NULL,
    schema_version VARCHAR NOT NULL,
    data BLOB NOT NULL,
    PRIMARY KEY (tick)
);
```

**Access Pattern:** Append-only writes, historical queries

### Scenarios (YAML)

**Location:** `scenarios/*.yaml`

**Format:**
```yaml
scenario_name: "basic_buyer_seller"
seed: 42
ticks: 100
agents:
  - type: "buyer"
    budget: 500000
  - type: "seller"
    properties: ["123 Main St"]
market_rules:
  clearing: "first_match"
```

---

## Testing Strategy

### Unit Tests (`@pytest.mark.unit`)

- Test individual functions/classes in isolation
- Mock external dependencies
- Fast execution (<100ms per test)
- Focus: correctness of logic

### Integration Tests (`@pytest.mark.integration`)

- Test multiple components together
- Use real dependencies (no mocks for core)
- Medium execution (<1s per test)
- Focus: component interaction

### Stage Gate Tests (`@pytest.mark.stage_gate`)

- Validate stage acceptance criteria
- Test end-to-end flows
- Verify architecture boundaries
- Focus: stage completion readiness

### Contamination Probes (`@pytest.mark.contamination`)

- Detect forbidden imports
- Verify layer boundaries
- Check for state leakage
- Focus: architecture integrity

### Property Tests (`@pytest.mark.property`)

- Use Hypothesis for property-based testing
- Generate edge cases automatically
- Verify invariants hold across inputs
- Focus: robustness

---

## Deployment Model

### Stage 0-3: Local Development Only

- Single-process execution
- Local file system for state
- No network dependencies
- CLI-only interface

### Stage 4-5: Multi-Scenario Support

- Batch scenario execution
- Parallel processing (pytest-xdist)
- Evidence aggregation
- Still local deployment

### Stage 6: Production Readiness

- Workflow replay capabilities
- Comprehensive logging (structlog)
- Audit trail export
- Potential cloud deployment (deferred to post-S6)

---

## Error Handling

### Typed Exceptions

All errors use custom exception hierarchy:

```python
class BECError(Exception): pass
class SimulationError(BECError): pass
class StateError(BECError): pass
class MarketError(BECError): pass
class AgentError(BECError): pass
class DecisionError(BECError): pass
```

**Rules:**
- Never use bare `except`
- Always provide context in exception message
- Log errors with structlog before raising
- Include stack traces in error artifacts

---

## Logging Strategy

### Structured Logging (structlog)

**Configuration:**
```python
import structlog

structlog.configure(
    processors=[
        structlog.processors.add_log_level,
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.dev.ConsoleRenderer()
    ]
)
```

**Usage:**
```python
log = structlog.get_logger()
log.info("simulation_started", seed=42, ticks=100)
log.error("market_clearing_failed", reason="no_matches", offers=5)
```

---

## CLI Interface (Stage 6)

### Commands

```bash
# Run a scenario
bec-re run scenarios/buyer_seller.yaml

# Validate scenario syntax
bec-re validate scenarios/*.yaml

# Export audit trail
bec-re audit --scenario buyer_seller --output audit_trail.json

# Show readiness summary
bec-re readiness --agent buyer_001
```

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | TBD | Initial implementation specification |
