# Stage Builder

## PURPOSE

Build exactly one stage safely.

---

## WHEN TO USE

Use when:
- implementing a new stage from roadmap
- building stage components after promotion
- adding features within current stage scope
- fixing bugs without crossing stage boundaries

---

## PROCESS

1. Read current stage from activation-gate-register
2. Read stage scope from roadmap
3. Read defer list for current stage
4. Confirm scope understanding
5. Identify minimal implementation needed
6. Implement code with strict typing
7. Write or update tests proving behavior
8. Run mandatory checks (test + arch)
9. Run stage-test if exists
10. Run walkthrough if applicable
11. Produce structured report

---

## REQUIRED COMMANDS

- make test
- make arch
- make stage-test (if exists)
- make walkthrough (if exists)

---

## FAILURE STANDARD

Stop immediately if:
- stage spec ambiguous
- defer list unclear
- need to touch Reserved/Deferred module
- test fails without clear cause
- architecture check fails
- reproducibility at risk

Do not work around failures. Report and block.

---

## OUTPUT

### Stage
S<n>

### Implemented
- [files changed]

### Tests Run
- test: ✅/❌
- arch: ✅/❌
- stage-test: ✅/❌/N/A
- walkthrough: ✅/❌/N/A

### Issues
- [blockers or ambiguities]

### Ready for Next
- Yes/No
