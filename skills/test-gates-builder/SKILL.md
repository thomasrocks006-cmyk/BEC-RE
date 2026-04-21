# Test & Gate Builder

## PURPOSE

Turn requirements into enforceable tests.

---

## WHEN TO USE

Use when:
- implementing new stage requirements
- adding architecture boundaries
- enforcing stage discipline
- preventing regression
- building contamination probes

---

## PROCESS

1. Identify the requirement to enforce
2. Ask: what must always be true?
3. Ask: what proves it?
4. Ask: what failure does this catch?
5. Determine test type (unit/integration/stage/contamination)
6. Write test with clear failure message
7. Verify test fails without implementation
8. Verify test passes with implementation
9. Document where test runs (local/CI/gate)
10. Document what the test blocks

---

## QUESTIONS

- what must always be true?
- what proves it?
- what failure does this catch?

---

## FAILURE STANDARD

Reject test if:
- assertion is vague or untestable
- test doesn't actually prove the requirement
- failure message unclear
- test is flaky or order-dependent
- test has hidden dependencies

Every test must catch a real failure mode.

---

## OUTPUT

### Tests Added
- [file paths and test names]

### Where They Run
- Local: make test / make stage-test / make contamination
- CI: [workflow name]
- Gate: stage-gate / nightly-regression

### What They Block
- [specific failure modes prevented]

### Verification
- ✅ Test fails without implementation
- ✅ Test passes with implementation
- ✅ Failure message clear
