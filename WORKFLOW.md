# 🎯 PER-PROMPT TESTING WORKFLOW

## Critical: Read This Before Every Prompt

This workflow **must** be followed for every single code change. No exceptions.

---

## The 5-Step Per-Prompt Loop

### 1️⃣ **IMPLEMENT**
Agent writes code for **current stage only**.

- Stay within stage boundaries
- One feature/component per prompt when possible
- No skipping ahead to future stages

---

### 2️⃣ **LOCAL TEST** (fast feedback)
```bash
make test
```

**Covers:**
- Unit tests
- Integration tests
- Fast feedback loop

**Expected:** All tests pass

---

### 3️⃣ **STRUCTURAL CHECK** (anti-drift mechanism)
```bash
make arch
```

**Covers:**
- Stage boundary violations
- Forbidden imports
- Layer ordering violations

**Expected:** No architecture violations

**This is your anti-Sonnet-drift mechanism** 🛡️

---

### 4️⃣ **STAGE TEST** (if applicable)
```bash
make stage-test
```

**Covers:**
- Stage-specific invariants
- Promotion readiness checks

**Expected:** Stage gates pass

---

### 5️⃣ **FUNCTIONAL WALKTHROUGH** (critical)
```bash
make walkthrough
```

**Covers:**
- End-to-end behavior
- System state transitions
- Integration points

**Expected:** System behaves correctly

**This is the difference between "code works" vs "system works"**

---

## 6️⃣ **MANDATORY REPORT**

After every prompt, output:

```
STAGE: S<N>

IMPLEMENTED:
- file1.py (created/modified)
- file2.py (created/modified)

TEST RESULTS:
- unit: ✅ pass / ❌ fail
- arch: ✅ pass / ❌ fail
- stage: ✅ pass / ❌ fail
- walkthrough: ✅ pass / ❌ fail

ISSUES:
- [list any blockers or ambiguities]

READY FOR NEXT PROMPT: yes/no
```

**This prevents silent failure.**

---

## Full Validation Before Commit

```bash
make full-check
```

Runs all checks in sequence:
1. test
2. arch
3. stage-test
4. walkthrough

---

## Additional Quality Gates

### Lint & Format
```bash
make lint        # Check only
make lint-fix    # Fix issues
```

### Type Checking
```bash
make type-check
```

### Coverage Analysis
```bash
make coverage
```

### Security Scanning
```bash
make security
```

---

## What Makes This System Special

Most projects test **code**.

We test:
- ✅ **Behavior**
- ✅ **Architecture**
- ✅ **Simulation integrity**
- ✅ **Readiness logic**

---

## Common Mistakes to Avoid

❌ Running tests only at the end → **too late**
❌ Trusting CI only → **too slow**
❌ Skipping walkthroughs → **builds "correct but useless" systems**
❌ Letting agent move ahead after partial pass → **drift**

---

## The Correct Mindset

Every prompt should answer:

> **"Is the system still valid after this change?"**

Not:

> ~~"Did the code compile?"~~

---

## Quick Reference

```bash
# Per-prompt loop
make test          # Fast unit + integration
make arch          # Architecture boundaries
make stage-test    # Stage gates
make walkthrough   # Functional validation
make full-check    # All of the above

# Quality gates
make lint          # Ruff linter
make type-check    # Mypy types
make coverage      # Branch coverage report
make security      # Vulnerabilities + secrets

# Utilities
make clean         # Remove artifacts
make help          # Show all commands
```

---

## Setup (First Time Only)

```bash
make setup
```

This will:
1. Install all dev dependencies
2. Set up pre-commit hooks
3. Create detect-secrets baseline
4. Prepare the environment

---

## Remember

**Every prompt = build → test → verify → gate → report**

This is not optional. This is how we prevent drift and maintain system integrity.
