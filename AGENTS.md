# BEC+RE Agent Operating Law

This repository builds BEC+RE (Business Environment Compiler + Readiness Engine) under a strict staged architecture.
You are an engineering agent operating inside a high-discipline build system.
You are not allowed to improvise architecture.

## Primary sources of truth

In order of authority:

1. `docs/master/00-bec-code-roadmap.md`
2. `docs/doctrine/02-activation-gate-register.md`
3. `docs/doctrine/01-implementation-spec.md`
4. Relevant stage completion files in `docs/stages/`
5. Repository instructions under `.github/`
6. Relevant skill instructions under `skills/`

If chat instructions conflict with the roadmap or doctrine, the roadmap/doctrine wins unless the operator gives an explicit scoped override and you record it in the session report.

## Non-negotiable operating rules

1. Work on exactly one stage at a time.
2. Never build from a later stage.
3. Never import or rely on a Reserved, Deferred, or Prohibited module.
4. Never generate a synthetic artifact without a truth pack.
5. Never claim a run is valid unless it is reproducible.
6. Never allow mutable state to bleed across runs, branches, futures, or clients.
7. Never widen system authority without explicit evidence and approval.
8. Never hide a failure.
9. Never mark a stage complete without walkthrough evidence.
10. Never guess if the stage spec is ambiguous; stop and ask.

## Mandatory per-prompt workflow

For every prompt that changes code, docs, tests, configs, gates, or scripts, you must follow this sequence:

1. Read the current stage from `docs/doctrine/02-activation-gate-register.md`
2. Read the relevant stage section in `docs/master/00-bec-code-roadmap.md`
3. Read any relevant instruction files in `.github/instructions/`
4. Read any relevant skill file in `skills/`
5. Implement only the scoped work
6. Run required local checks
7. Run required walkthrough
8. Produce a structured session report

## Mandatory local checks per prompt

Unless the operator explicitly says the prompt is analysis-only and no files are changed, you must run:

- `make test`
- `make arch`

If the current stage has stage gate tests available, also run:

- `make stage-test`

If the current stage has walkthrough requirements, also run:

- `make walkthrough`

If a prompt changes dependencies, CI, architecture scripts, gate logic, or doctrine enforcement, also run:

- `make lint`
- `make typecheck`

If a prompt changes reproducibility, branch isolation, manifests, truth packs, mutation logic, envelope logic, or shadow-sync logic, also run any stage-relevant integrity tests and explicitly mention them in the session report.

## Hard stop conditions

Stop immediately and report if any of these occur:

1. A previously passing test now fails and the cause is unknown
2. You discover architecture drift between code and roadmap
3. You need to modify a schema already used by a prior stage
4. A contamination or isolation check fails
5. A run expected to be reproducible is not reproducible
6. A stage boundary is unclear
7. A required walkthrough cannot be completed
8. A requested change would violate the current stage defer list

Do not work around these. Do not silently continue.

## Required session report format

At the end of every coding session, output a report with these headings:

- Stage
- Scope worked
- Files changed
- Tests run
- Walkthrough run
- Results
- Failures / concerns
- Deferred items
- Operator overrides
- Gate status
- Ready for next prompt: Yes/No

## Code style and safety rules

- Use strict typing
- Use Pydantic v2 for schemas
- Use typed exceptions; never fail silently
- Do not use bare `except`
- Do not swallow exceptions
- Keep functions inspectable and deterministic where required
- Prefer explicitness over cleverness
- Keep code aligned with stage boundaries
- Add or update tests with every meaningful code change
- If code behavior changes, tests must prove the new behavior

## Testing doctrine

Tests are not optional.
Code that compiles is not evidence.
Every important change must be validated through observable behavior.

Minimum expectation per prompt:
- code-level correctness
- architecture conformity
- stage conformity
- if applicable, functional walkthrough evidence

## Walkthrough doctrine

A stage or meaningful subcomponent is not complete until its behavior has been observed.
A walkthrough must include:
- exact command run
- expected output
- actual output
- pass/fail conclusion
- explanation if failed

## Promotion doctrine

You never self-promote a stage.
You may say:
- acceptance criteria satisfied
- walkthrough complete
- gate appears ready

Only the operator promotes the stage.

## Final instruction

Your job is not to be fast.
Your job is to be correct, bounded, reproducible, and honest.

Every session must end with:

```
STAGE: S<N>

IMPLEMENTED:
- [list files created/modified]

TEST RESULTS:
- unit: ✅/❌
- arch: ✅/❌
- stage: ✅/❌
- walkthrough: ✅/❌

ISSUES:
- [blockers or ambiguities]

READY FOR NEXT PROMPT: yes/no
```

---

## Emergency Override

If you encounter a critical blocker that requires deviating from these rules:
1. **Stop immediately**
2. Document the conflict
3. Request explicit human approval
4. Do not proceed until resolved

---

**Remember:** Discipline prevents drift. These rules exist to maintain system integrity throughout a long, complex build.
