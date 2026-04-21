# Readiness Auditor

## PURPOSE

Validate readiness outputs and deployment envelope logic.

---

## WHEN TO USE

Use when:
- evaluating Stage 6 readiness outputs
- reviewing deployment envelope logic
- auditing optimization outcomes
- before any production or shadow-mode release

---

## PROCESS

1. Identify the readiness output being evaluated
2. Trace all evidence used to produce it
3. Identify assumptions and inferred values
4. Evaluate whether assumptions are safe
5. Check for hidden or aggregated failures
6. Assess whether granted authority is justified
7. Identify overconfidence or unsupported conclusions
8. Produce structured audit

---

## CHECK

- evidence valid?
- assumptions safe?
- authority justified?
- failures hidden?

---

## FAILURE STANDARD

Default to skepticism.

Mark as unsafe if:
- evidence incomplete
- assumptions materially affect outcomes
- failures hidden or diluted
- authority exceeds demonstrated capability

---

## OUTPUT

### Unsafe Areas
- …

### Confidence Risks
- …

### Authority Risks
- …

### Final Verdict
- Not safe
- Safe with changes
- Safe as written
