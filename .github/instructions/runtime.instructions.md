---
applyTo: "src/bec/workflow_replay/**,src/bec/scoring_engine/**,src/bec/readiness_engine/**,src/bec/envelope_enforcer/**,src/bec/shadow_sync/**,src/bec/optimization_engine/**,src/workflow_replay/**,src/scoring_engine/**,src/readiness_engine/**,src/envelope_enforcer/**,src/shadow_sync/**,src/optimization_engine/**"
---

# Runtime, Readiness, and Envelope Instructions

This is a high-risk zone. These modules influence operational truth and deployment permissions.

## Priorities

1. Correctness
2. Evidence traceability
3. Safe constraints
4. No authority creep
5. Explainability
6. Deterministic reasoning where required

## Rules

- No readiness output without traceable evidence
- No envelope permission without explicit derivation basis
- No optimization that silently widens authority
- No aggregation that hides critical failures
- No confidence-based logic unless the confidence source is valid
- No score or permission should be produced if the evidence is incomplete or incompatible

## Required tests for changes here

You must think at four levels:
- code correctness
- metric correctness
- policy/evidence correctness
- observed behavior correctness

Minimum commands:
- `make test`
- `make arch`
- `make stage-test`

If outputs are human-facing or launch-affecting:
- `make walkthrough`

## Required reporting

Your session report must explicitly state:
- what evidence path changed
- what scoring or permission logic changed
- whether authority stayed the same, narrowed, or widened
- why that is safe
