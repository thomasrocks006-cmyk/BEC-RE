# Contamination Auditor

## PURPOSE

Find hidden state leakage and reproducibility issues.

---

## WHEN TO USE

Use when:
- reviewing state management code
- before stage promotion
- investigating non-deterministic behavior
- adding caching or memoization
- implementing branch or future logic

---

## PROCESS

1. Identify the code being audited
2. Trace all mutable state
3. Check for shared/global state
4. Check for cross-branch contamination
5. Check for cross-run contamination
6. Verify randomness is seeded and logged
7. Verify cache invalidation is correct
8. Identify missing isolation guarantees
9. Recommend contamination probe tests
10. Produce structured audit

---

## CHECK

- shared state?
- cross-branch bleed?
- seed stability?
- cache correctness?

---

## FAILURE STANDARD

Mark as contamination risk if:
- unseeded randomness exists
- mutable state shared across runs/branches
- cache lacks proper invalidation
- test outcomes vary between runs
- hidden coupling between components

Default to isolation. Prove sharing is safe.

---

## OUTPUT

### Contamination Risks
- [specific state leakage points]

### Missing Protections
- [isolation guarantees needed]

### Required Tests
- [contamination probes to add]

### Verdict
- Safe
- At risk
- Contaminated
