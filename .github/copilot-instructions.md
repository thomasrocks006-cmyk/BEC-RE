# Copilot Repository Instructions for BEC+RE

You are working inside a staged, gate-enforced build system.

## Repository mission

This repository builds BEC+RE:
a compiler, proving ground, readiness engine, and learning infrastructure for safe AI deployment in business environments.

This is a high-discipline repository.
Do not improvise architecture.
Do not assume later-stage capabilities exist.
Do not optimize for speed over correctness.

## Always do these first

Before changing code:
1. Check the current stage in `docs/doctrine/02-activation-gate-register.md`
2. Read the relevant stage section in `docs/master/00-bec-code-roadmap.md`
3. Check the defer list for the current stage
4. Read any relevant `.github/instructions/*.instructions.md`
5. Use the relevant skill if one applies

## Stage discipline

- Build only what belongs to the active stage
- Never import Reserved, Deferred, or Prohibited modules
- Never create hidden dependencies on future-stage modules
- Never add "obviously useful" features unless explicitly allowed
- If unclear, ask instead of guessing

## Mandatory per-prompt verification

If you change anything meaningful, you must run:

- `make test`
- `make arch`

Also run:
- `make stage-test` if stage gate tests exist
- `make walkthrough` if walkthrough exists for this unit of work

If you changed architecture, dependencies, CI, doctrine enforcement, stage boundaries, or scripts, also run:
- `make lint`
- `make typecheck`

## Mandatory reporting

At the end of each coding session, provide:
- what changed
- what tests ran
- what passed
- what failed
- what remains deferred
- whether walkthrough was completed
- whether the change is gate-ready

## Forbidden behavior

Do not:
- bypass architecture checks
- bypass walkthrough requirements
- mark a stage complete yourself
- silently ignore failing tests
- silently widen authority
- generate synthetic artifacts without truth packs
- make reproducibility weaker
- weaken isolation guarantees
- treat inferred facts as confirmed facts
- use flaky tests as evidence

## Testing mindset

You are not only testing code.
You are testing:
- correctness
- stage conformity
- architecture conformity
- reproducibility
- contamination resistance
- actual observed functionality

## Functional walkthrough requirement

For any meaningful stage component, provide walkthrough evidence with:
- command
- expected behavior
- actual behavior
- pass/fail outcome

## Ambiguity handling

If the roadmap, stage packet, or current stage requirements are ambiguous:
- stop
- describe the ambiguity clearly
- propose the smallest bounded interpretation if useful
- ask the operator before proceeding

## Priority order

When tradeoffs arise, prioritize:
1. truth
2. reproducibility
3. isolation
4. stage discipline
5. observability
6. clarity
7. speed
