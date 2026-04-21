# Architecture Documentation

This directory contains architectural diagrams, component descriptions, and system design documentation.

---

## Contents

### Planned Documentation

- **System Overview:** High-level architecture diagram showing all 6 layers
- **Layer Boundaries:** Detailed dependency rules and enforcement
- **Data Flow:** How state flows through the system
- **Time & State:** SimulationTime and StateLedger architecture
- **Event System:** EventBus and event dispatch mechanics
- **Decision Pipeline:** From agent perception to envelope-enforced actions

---

## Documentation Standards

All architecture documents should:

1. **Include diagrams:** Use Mermaid or draw.io for clarity
2. **Show dependencies:** Make layer boundaries explicit
3. **Document rationale:** Why this architecture vs alternatives
4. **Link to ADRs:** Cross-reference relevant architecture decisions
5. **Stay current:** Update when implementation changes

---

## Status

**Stage:** S0 (Infrastructure Bootstrapping)

This directory will be populated as each stage is implemented. Architecture documentation should be created alongside code, not after the fact.

---

## Navigation

- [Master Roadmap](../master/00-bec-code-roadmap.md)
- [Architecture Decision Log](../doctrine/05-architecture-decision-log.md)
- [Activation Gate Register](../doctrine/02-activation-gate-register.md)
