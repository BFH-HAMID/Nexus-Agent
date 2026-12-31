---
name: v04-developer-experience-optimizer
description: Performance procedure for developer experience (5 specialist
---

# Performance — Developer Experience

Applies to the 5 `developer-experience-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves CLI ergonomics, onboarding, templates, docs-as-code.
- You need a repeatable performance workflow grounded in typer, mkdocs, devcontainer.
- The outcome must be judged by time to first success, command errors, docs freshness.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for time to first success and command errors.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `typer`: produce evidence
- `mkdocs`: produce evidence
- `devcontainer`: validate a change
- `just`: produce evidence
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

- `developer-experience-optimizer-lead`
- `developer-experience-optimizer-senior`
- `developer-experience-optimizer-principal`
- `developer-experience-optimizer-forensic`
- `developer-experience-optimizer-pragmatic`
