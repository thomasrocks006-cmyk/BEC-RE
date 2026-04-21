# BEC-RE Code Roadmap

**Status:** MASTER EXECUTION SPECIFICATION
**Version:** 1.0.0
**Authority:** This document is the source of truth for all implementation work.

---

## Purpose

This roadmap defines the exact sequence of implementation stages for BEC-RE (Bitcoin Economic Capability - Real Estate). Each stage is a discrete packet of work with:

- **Clear scope boundaries** (what's in, what's deferred)
- **Acceptance criteria** (measurable outcomes)
- **Architecture constraints** (layer boundaries)
- **Stage gate tests** (automated validation)

---

## Stage Sequencing

**Build order is mandatory.** Do not skip stages or build out of sequence.

```
S1: Core Time & State System
  ↓
S2: Simulation Framework
  ↓
S3: Market Mechanics
  ↓
S4: Agent Intelligence
  ↓
S5: Decision Scoring & Readiness
  ↓
S6: Workflow Replay & Integration
```

---

## Stage 1: Core Time & State System

**Status:** PLANNING
**Target:** Deterministic time primitives + immutable state ledger

### Scope

**IN SCOPE:**
- `SimulationTime`: timestamp primitives, delta math, freezable clock
- `StateSnapshot`: versioned immutable snapshots (COW semantics)
- `StateLedger`: append-only state history with schema versioning
- `PropertySchema`: schema evolution with version metadata
- Basic determinism tests (fixed time, reproducible snapshots)

**DEFERRED:**
- Real-world time integration (wall clock)
- State pruning/compaction
- Multi-tenant state isolation
- Performance optimization

### Acceptance Criteria

- [ ] Simulation can freeze time at arbitrary tick
- [ ] State can be snapshot at any tick with reproducible hash
- [ ] Schema can evolve with backward compatibility checks
- [ ] All tests are deterministic (same input → same output)
- [ ] Architecture check passes (no upward dependencies)

### Architecture Constraints

**Layer:** `core`
**Dependencies:** Standard library only
**Exports to:** `simulation`, `state_ledger`

### Stage Gate Tests

Located in `tests/stage_gates/test_s1_gates.py`:

- `test_time_determinism()`: Time operations are fully deterministic
- `test_snapshot_immutability()`: Snapshots cannot be mutated after creation
- `test_schema_versioning()`: Schema version changes are detected and handled
- `test_state_reproducibility()`: Same operations produce identical state hashes

---

## Stage 2: Simulation Framework

**Status:** NOT_STARTED
**Target:** Event-driven simulation with World Model coordination

### Scope

**IN SCOPE:**
- `World`: central coordinator for market rules + agent roster
- `EventBus`: typed event dispatch (time-ordered queue)
- `SimulationRunner`: tick loop with deterministic execution
- Query API for world state (current properties, agents, market state)

**DEFERRED:**
- Advanced event filtering
- Event replay/rewind
- Distributed simulation

### Acceptance Criteria

- [ ] World can register agents and markets
- [ ] EventBus dispatches events in deterministic order
- [ ] SimulationRunner executes exactly N ticks reproducibly
- [ ] Query API returns consistent snapshots

### Architecture Constraints

**Layer:** `simulation`
**Dependencies:** `core`
**Exports to:** `market`, `agent`

### Stage Gate Tests

Located in `tests/stage_gates/test_s2_gates.py`:

- `test_deterministic_event_order()`: Events always fire in same order given same inputs
- `test_world_registration()`: Agents/markets can register and be queried
- `test_tick_reproducibility()`: N ticks produce identical final state

---

## Stage 3: Market Mechanics

**Status:** NOT_STARTED
**Target:** Property listings, offers, clearing logic (no AI)

### Scope

**IN SCOPE:**
- `PropertyListing`: publish/unpublish mechanics
- `Offer`: submission and acceptance logic
- `MarketClearingRule`: deterministic matching algorithm
- Basic market query API (available listings, pending offers)

**DEFERRED:**
- Dynamic pricing intelligence
- Multi-market coordination
- Market maker agents

### Acceptance Criteria

- [ ] Listings can be published and queried
- [ ] Offers can be submitted and matched deterministically
- [ ] Clearing rules execute without randomness
- [ ] Market state is queryable and consistent

### Architecture Constraints

**Layer:** `market`
**Dependencies:** `core`, `simulation`
**Exports to:** `agent`

### Stage Gate Tests

Located in `tests/stage_gates/test_s3_gates.py`:

- `test_listing_lifecycle()`: Publish → query → unpublish flow works
- `test_offer_matching()`: Offers match deterministically
- `test_market_state_queries()`: Query API returns correct market state

---

## Stage 4: Agent Intelligence

**Status:** NOT_STARTED
**Target:** Decision-making agents with inspectable reasoning

### Scope

**IN SCOPE:**
- `AgentDecisionEngine`: templated decision logic
- `ScoreCard`: transparent scoring with documented criteria
- Decision tracing (why agent chose X over Y)
- Basic agent archetypes (buyer, seller, investor)

**DEFERRED:**
- Learning/adaptation
- Multi-agent negotiation
- External data integration

### Acceptance Criteria

- [ ] Agents can evaluate opportunities and produce scored options
- [ ] Decision traces are human-readable
- [ ] ScoreCards document all scoring factors
- [ ] Agent decisions are deterministic given same world state

### Architecture Constraints

**Layer:** `agent`
**Dependencies:** `core`, `simulation`, `market`
**Exports to:** `decision`

### Stage Gate Tests

Located in `tests/stage_gates/test_s4_gates.py`:

- `test_agent_scoring()`: Agents produce consistent scores
- `test_decision_tracing()`: Decision reasoning is captured and readable
- `test_agent_determinism()`: Same state → same decision

---

## Stage 5: Decision Scoring & Readiness

**Status:** NOT_STARTED
**Target:** Evidence-based capability scoring + envelope enforcement

### Scope

**IN SCOPE:**
- `ReadinessEngine`: evaluate agent capability bands (LOW/MED/HIGH)
- `ScoringEngine`: map evidence to readiness scores
- `EnvelopeEnforcer`: block actions outside readiness bands
- Audit trail for all capability decisions

**DEFERRED:**
- Machine learning-based scoring
- Real-time capability adjustment
- External evidence sources

### Acceptance Criteria

- [ ] Agents have explicit readiness bands per decision type
- [ ] Scoring logic is traceable to evidence
- [ ] Envelope enforcer blocks unauthorized actions
- [ ] Audit trail captures all readiness checks

### Architecture Constraints

**Layer:** `decision`
**Dependencies:** `core`, `simulation`, `market`, `agent`
**Exports to:** `integration`

### Stage Gate Tests

Located in `tests/stage_gates/test_s5_gates.py`:

- `test_readiness_bands()`: Bands are assigned based on evidence
- `test_envelope_enforcement()`: Unauthorized actions are blocked
- `test_scoring_traceability()`: Scores trace to specific evidence

---

## Stage 6: Workflow Replay & Integration

**Status:** NOT_STARTED
**Target:** End-to-end orchestration + human-readable walkthroughs

### Scope

**IN SCOPE:**
- `WorkflowReplay`: load scenario, run simulation, capture outcomes
- Walkthrough evidence (narrative + data artifacts)
- Integration test suite (multi-agent scenarios)
- CLI tool for running scenarios

**DEFERRED:**
- Web UI
- Real-time monitoring
- Cloud deployment

### Acceptance Criteria

- [ ] Scenarios can be defined as YAML and executed
- [ ] Walkthrough evidence is generated automatically
- [ ] Integration tests cover multi-agent interactions
- [ ] CLI tool provides clear output for debugging

### Architecture Constraints

**Layer:** `integration`
**Dependencies:** All prior layers

### Stage Gate Tests

Located in `tests/stage_gates/test_s6_gates.py`:

- `test_scenario_replay()`: YAML scenarios execute deterministically
- `test_walkthrough_evidence()`: Evidence files are generated and complete
- `test_integration_coverage()`: All critical flows are tested

---

## Stage Completion Checklist

Before promoting a stage to ACTIVE:

- [ ] All acceptance criteria met
- [ ] All stage gate tests passing
- [ ] Architecture check passing (no layer violations)
- [ ] Contamination probes passing (no forbidden imports)
- [ ] Walkthrough evidence documented
- [ ] Activation gate register updated

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | TBD | Initial roadmap specification |
