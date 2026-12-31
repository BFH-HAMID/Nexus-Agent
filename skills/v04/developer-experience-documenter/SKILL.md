---
name: v04-developer-experience-documenter
description: Documentation procedure for developer experience (5 speciali
---

# Documentation — Developer Experience

Applies to the 5 `developer-experience-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves CLI ergonomics, onboarding, templates, docs-as-code.
- You need a repeatable documentation workflow grounded in typer, mkdocs, devcontainer.
- The outcome must be judged by time to first success, command errors, docs freshness.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for time to first success and command errors.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `typer`: produce evidence
- `mkdocs`: validate a change
- `devcontainer`: inspect state
- `just`: produce evidence
- `pre-commit`: validate a change

## Verification checklist

- [ ] `time to first success` checked against baseline
- [ ] `command errors` checked against baseline
- [ ] `docs freshness` checked against baseline
- [ ] `setup steps` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `developer-experience-documenter-lead`
- `developer-experience-documenter-senior`
- `developer-experience-documenter-principal`
- `developer-experience-documenter-forensic`
- `developer-experience-documenter-pragmatic`
