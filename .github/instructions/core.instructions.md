---
applyTo: "src/bec/core/**,src/bec/world_model/**,src/bec/state_ledger/**,src/bec/oracle/**,src/core/**,src/world_model/**,src/state_ledger/**,src/oracle/**"
---

# Core Systems Instructions

You are working in the deterministic backbone of BEC+RE.

## Priorities

1. Determinism
2. Truth lineage
3. Reproducibility
4. Schema/version integrity
5. Inspectability
6. Isolation

## Rules

- Do not introduce hidden randomness
- All randomness must come from explicit seeded paths
- Prefer immutable objects and explicit state transitions
- Every persisted object must have strict schema discipline
- Never weaken provenance tracking
- Never silently coerce ambiguous values
- Never add mutable shared state
- Never use convenience shortcuts that obscure run lineage

## Required tests for changes here

If you change code in these areas, add or update tests for:
- deterministic behavior
- schema validation
- version compatibility if relevant
- provenance preservation if relevant
- failure behavior via typed exceptions

Also run:
- `make test`
- `make arch`
- `make typecheck`

If you touched manifests, seeds, version sets, truth packs, or ledger behavior, explicitly mention reproducibility validation in the session report.

## What good changes look like

- small, explicit, test-backed
- clear data contracts
- no hidden side effects
- easy to reason about on rerun

## What bad changes look like

- implicit state
- unclear defaults
- mutable leakage
- silent schema drift
- convenience code that weakens inspectability
