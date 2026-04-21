---
applyTo: "docs/**,.github/workflows/**,AGENTS.md,.github/copilot-instructions.md"
---

# Documentation and Workflow Instructions

This repository treats doctrine and implementation state as operational artifacts.

## Rules

- Never mark a capability as active unless its gate has passed
- Never describe future-stage capability as current capability
- Keep the activation gate register aligned with actual code state
- Keep stage completion files honest and evidence-based
- Keep workflow files synchronized with real local commands and gates
- When changing workflow or doctrine files, explain why in the session report

## Required checks

If you change docs that affect build behavior, workflow gating, or stage status:
- `make arch`
- `make test` if scripts or gate logic changed
- `make stage-test` if stage promotion behavior changed

## Required session note

Explicitly say whether the change is:
- doctrine only
- workflow only
- status only
- implementation-affecting
