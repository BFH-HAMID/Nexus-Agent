---
name: v04-developer-experience-migrator
description: Migration procedure for developer experience (5 specialists)
---

# Migration — Developer Experience

Applies to the 5 `developer-experience-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves CLI ergonomics, onboarding, templates, docs-as-code.
- You need a repeatable migration workflow grounded in typer, mkdocs, devcontainer.
- The outcome must be judged by time to first success, command errors, docs freshness.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for time to first success and command errors.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `typer`: produce evidence
- `mkdocs`: inspect state
- `devcontainer`: validate a change
- `just`: enforce a guardrail
- `pre-commit`: enforce a guardrail

## Verification checklist

- [ ] `time to first success` checked against baseline
- [ ] `command errors` checked against baseline
- [ ] `docs freshness` checked against baseline
- [ ] `setup steps` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `developer-experience-migrator-lead`
- `developer-experience-migrator-senior`
- `developer-experience-migrator-principal`
- `developer-experience-migrator-forensic`
- `developer-experience-migrator-pragmatic`
