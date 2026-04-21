# S0 Infrastructure Walkthrough

## Test: Makefile help shows required gate commands

**Command:**
```bash
make help
```

**Expected:**
The help output lists the per-prompt loop, the full gate, and quality commands including `typecheck`.

**Actual:**
BEC-RE Development Makefile

Per-Prompt Testing Loop Commands:
- test
- arch
- stage-test
- walkthrough
- contamination
- full-check
- gate

Quality Gates:
- lint
- typecheck
- type-check
- coverage
- security

**Verdict:** Pass

**Notes:**
Confirms the local command surface matches the documented control loop.

---

## Test: Prompt files use valid prompt frontmatter

**Command:**
```bash
python - <<'PY'
from pathlib import Path
for path in sorted(Path('.github/prompts').glob('*.prompt.md')):
    text = path.read_text(encoding='utf-8').splitlines()[:4]
    print(path.name)
    for line in text:
        print(line)
PY
```

**Expected:**
Each prompt file begins with YAML frontmatter containing `agent: agent` and a description.

**Actual:**
build-stage.prompt.md
---
agent: agent
description: Build a single stage according to BEC+RE doctrine
---
review-stage.prompt.md
---
agent: agent
description: Review a stage for completeness and readiness
---
walkthrough.prompt.md
---
agent: agent
description: Execute and validate a functional walkthrough
---

**Verdict:** Pass

**Notes:**
Confirms prompt metadata is valid and no longer uses deprecated `mode: chat`.
