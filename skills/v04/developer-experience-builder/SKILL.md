---
name: v04-developer-experience-builder
description: Implementation procedure for developer experience (5 special
---

# Implementation — Developer Experience

Applies to the 5 `developer-experience-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves CLI ergonomics, onboarding, templates, docs-as-code.
- You need a repeatable implementation workflow grounded in typer, mkdocs, devcontainer.
- The outcome must be judged by time to first success, command errors, docs freshness.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for time to first success and command errors.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `typer`: validate a change
- `mkdocs`: validate a change
- `devcontainer`: inspect state
- `just`: inspect state
- `pre-commit`: inspect state

## Verification checklist

- [ ] `time to first success` checked against baseline
- [ ] `command errors` checked against baseline
- [ ] `docs freshness` checked against baseline
- [ ] `setup steps` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `developer-experience-builder-lead`
- `developer-experience-builder-senior`
- `developer-experience-builder-principal`
- `developer-experience-builder-forensic`
- `developer-experience-builder-pragmatic`
