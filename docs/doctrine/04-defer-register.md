# Defer Register

**Status:** CANONICAL RECORD
**Purpose:** Track deferred features and their rationale.

---

## Defer Rules

**Before deferring:**

1. Document **why** (reason + risk)
2. Document **when** (which future stage)
3. Document **impact** (what's blocked by deferral)

**Deferred features are NOT second-class.** They are intentionally postponed for focus.

---

## Active Deferrals

### D001: Real-World Time Integration

**Deferred From:** S1 (Core Time & State)
**Target Stage:** Post-S6
**Reason:** Wall-clock time introduces non-determinism. Simulation time is sufficient for validation.
**Impact:** Cannot run simulations synchronized to real-world events.
**Risk:** Low (simulation time covers all current use cases).

---

### D002: State Pruning/Compaction

**Deferred From:** S1 (Core Time & State)
**Target Stage:** Post-S6 (or when performance degrades)
**Reason:** Premature optimization. Full history is useful for debugging.
**Impact:** State ledger grows unbounded.
**Risk:** Medium (may hit memory limits in long-running simulations).

---

### D003: Multi-Tenant State Isolation

**Deferred From:** S1 (Core Time & State)
**Target Stage:** Post-S6
**Reason:** Single-tenant execution is simpler and sufficient for early stages.
**Impact:** Cannot run concurrent simulations in same process.
**Risk:** Low (separate processes are acceptable).

---

### D004: Advanced Event Filtering

**Deferred From:** S2 (Simulation Framework)
**Target Stage:** S4 or later (when agent needs become clearer)
**Reason:** Simple event bus is sufficient; don't over-engineer.
**Impact:** Agents receive all events (may need manual filtering).
**Risk:** Low (manageable event volumes in early stages).

---

### D005: Event Replay/Rewind

**Deferred From:** S2 (Simulation Framework)
**Target Stage:** Post-S6 (when debugging requires it)
**Reason:** State snapshots provide sufficient time-travel. Replay is more complex.
**Impact:** Cannot replay from arbitrary event in history.
**Risk:** Low (snapshots + determinism enable replay from tick 0).

---

### D006: Distributed Simulation

**Deferred From:** S2 (Simulation Framework)
**Target Stage:** Post-S6
**Reason:** Distributed systems are complex. Local execution is sufficient.
**Impact:** Cannot scale to massive agent populations.
**Risk:** Medium (may be needed for large-scale experiments).

---

### D007: Dynamic Pricing Intelligence

**Deferred From:** S3 (Market Mechanics)
**Target Stage:** Post-S6 (or when market sophistication is needed)
**Reason:** Deterministic pricing is simpler and more predictable.
**Impact:** Market prices do not respond to supply/demand dynamics.
**Risk:** Low (goal is decision governance, not market simulation).

---

### D008: Multi-Market Coordination

**Deferred From:** S3 (Market Mechanics)
**Target Stage:** Post-S6
**Reason:** Single market is sufficient for validation.
**Impact:** Cannot model cross-market arbitrage or migration.
**Risk:** Low (single market covers core decision flows).

---

### D009: Market Maker Agents

**Deferred From:** S3 (Market Mechanics)
**Target Stage:** S4 or later (when agent sophistication increases)
**Reason:** Complexity not needed for basic market clearing.
**Impact:** Market liquidity is externally managed.
**Risk:** Low (manual liquidity provision is acceptable).

---

### D010: Learning/Adaptation Agents

**Deferred From:** S4 (Agent Intelligence)
**Target Stage:** Post-S6
**Reason:** Static decision templates are inspectable and deterministic. ML adds complexity.
**Impact:** Agents do not improve over time.
**Risk:** Medium (limits long-term agent sophistication).

---

### D011: Multi-Agent Negotiation

**Deferred From:** S4 (Agent Intelligence)
**Target Stage:** Post-S6
**Reason:** Direct offers are simpler. Negotiation adds protocol complexity.
**Impact:** Agents cannot haggle or counter-offer.
**Risk:** Low (direct offers cover basic market mechanics).

---

### D012: External Data Integration

**Deferred From:** S4 (Agent Intelligence) + S5 (Scoring)
**Target Stage:** Post-S6
**Reason:** Simulation-only evidence is sufficient for validation. External data introduces non-determinism.
**Impact:** Agents cannot use real-world market data for decisions.
**Risk:** Medium (limits realism of decision scenarios).

---

### D013: Machine Learning-Based Scoring

**Deferred From:** S5 (Decision Scoring & Readiness)
**Target Stage:** Post-S6
**Reason:** Rule-based scoring is transparent and traceable. ML is opaque.
**Impact:** Scoring logic is static and must be manually updated.
**Risk:** Low (transparency > sophistication).

---

### D014: Real-Time Capability Adjustment

**Deferred From:** S5 (Decision Scoring & Readiness)
**Target Stage:** Post-S6
**Reason:** Batch scoring (per tick) is simpler and more predictable.
**Impact:** Readiness bands do not update instantly.
**Risk:** Low (tick-based updates are sufficient).

---

### D015: External Evidence Sources

**Deferred From:** S5 (Decision Scoring & Readiness)
**Target Stage:** Post-S6
**Reason:** Simulation evidence is sufficient for validation.
**Impact:** Cannot score based on real-world credentials or certifications.
**Risk:** Low (simulation evidence covers core use cases).

---

### D016: Web UI

**Deferred From:** S6 (Workflow Replay & Integration)
**Target Stage:** Post-S6
**Reason:** CLI is sufficient for development. UI is complex.
**Impact:** No graphical interface for scenario execution.
**Risk:** Low (CLI + walkthroughs are sufficient).

---

### D017: Real-Time Monitoring

**Deferred From:** S6 (Workflow Replay & Integration)
**Target Stage:** Post-S6
**Reason:** Post-run analysis is sufficient. Real-time monitoring adds overhead.
**Impact:** Cannot observe simulation while it runs.
**Risk:** Low (determinism enables replay for debugging).

---

### D018: Cloud Deployment

**Deferred From:** S6 (Workflow Replay & Integration)
**Target Stage:** Post-S6
**Reason:** Local execution is sufficient for validation.
**Impact:** Cannot run simulations in cloud environments.
**Risk:** Low (local execution covers development needs).

---

## Defer Review Process

Deferrals should be reviewed:

- **Per stage:** Before stage completion (are any deferrals now critical?)
- **Per quarter:** For long-running projects
- **On blockers:** If a deferred feature is blocking progress, escalate

---

## Escalation Criteria

A deferral should be escalated (brought into current stage) if:

1. **Blocking:** Deferred feature is now blocking acceptance criteria
2. **Risk elevated:** Risk has increased from LOW to MEDIUM/HIGH
3. **External requirement:** Customer or stakeholder now requires it

---

## Version History

| Date | Change | Notes |
|------|--------|-------|
| [TBD] | Initial deferrals | Captured from S0-S6 roadmap |
