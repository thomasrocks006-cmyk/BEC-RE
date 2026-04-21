# Stage Reviewer

## PURPOSE

Determine if stage is actually ready for promotion.

---

## WHEN TO USE

Use when:
- stage claims to be complete
- before requesting stage promotion
- before adding stage-gate label to PR
- when validating stage completion file

---

## PROCESS

1. Identify stage under review
2. Read roadmap expectations for stage
3. Verify all expected modules exist
4. Check for modules from later stages
5. Verify no defer list violations
6. Review test coverage and quality
7. Validate walkthrough exists and passes
8. Run all gate checks (test, arch, stage-test, walkthrough)
9. Identify gaps, risks, concerns
10. Produce verdict with justification

---

## CHECK

- scope correct
- no future-stage logic
- tests meaningful
- walkthrough valid
- no hidden risk

---

## FAILURE STANDARD

Mark as "not ready" if:
- missing required functionality
- tests fail or are insufficient
- architecture violations exist
- walkthrough missing or fails
- reproducibility not proven
- hidden dependencies on future stages

Do not recommend promotion with uncertainty.

---

## OUTPUT

### Stage Reviewed
S<n>

### Scope
✅/❌ [notes]

### Tests
✅/❌ [notes]

### Architecture
✅/❌ [notes]

### Evidence
✅/❌ [notes]

### Missing Items
- [list]

### Risks
- [list]

### Verdict
- Not ready
- Nearly ready
- Ready

### Blocker Count
[n]
