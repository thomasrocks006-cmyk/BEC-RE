---
applyTo: "tests/**,scripts/verify_*.py,scripts/architecture_check.py,scripts/run_walkthrough.py,scripts/contamination_probe.py"
---

# Testing and Gates Instructions

You are working in the enforcement layer of BEC+RE.
This layer is as important as product logic.

## Priorities

1. Detect real failures
2. Prevent silent drift
3. Keep tests deterministic where intended
4. Enforce stage boundaries
5. Preserve trust in gate results

## Rules

- Every test must assert something observable
- Avoid vague tests that only assert importability unless importability is the point
- Do not add flaky tests
- Do not use retries to hide nondeterminism
- If a test depends on order, that is a bug unless explicitly designed and documented
- Use clear fixtures and explicit expectations
- Prefer narrow test names that reflect the invariant under test
- Every bug that matters should eventually become a regression test

## Required test layers to think about

For any significant change, ask:
- what is the unit test?
- what is the integration test?
- what is the stage/gate implication?
- what is the walkthrough implication?
- is there a contamination or reproducibility risk?

## Required local commands

Minimum:
- `make test`
- `make arch`

If stage gates exist:
- `make stage-test`

If functional behavior changed:
- `make walkthrough`

If contamination, branching, reproducibility, or manifests changed:
- run the relevant deeper integrity tests and name them explicitly in the session report

## Walkthrough discipline

Walkthroughs are not decorative.
A walkthrough must verify:
- the system can actually be run
- outputs/logs/artifacts exist
- behavior matches expectation

A walkthrough file or evidence block must contain:
- command run
- expected result
- actual result
- pass/fail
- reason if failed

## Forbidden

- no "should probably work" language
- no tests without assertions
- no claiming coverage without naming what was covered
- no merging failing enforcement code
