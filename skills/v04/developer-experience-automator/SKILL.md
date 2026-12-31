---
name: v04-developer-experience-automator
description: Automation procedure for developer experience (5 specialists
---

# Automation — Developer Experience

Applies to the 5 `developer-experience-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves CLI ergonomics, onboarding, templates, docs-as-code.
- You need a repeatable automation workflow grounded in typer, mkdocs, devcontainer.
- The outcome must be judged by time to first success, command errors, docs freshness.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for time to first success and command errors.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `typer`: enforce a guardrail
- `mkdocs`: inspect state
- `devcontainer`: inspect state
- `just`: validate a change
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

- `developer-experience-automator-lead`
- `developer-experience-automator-senior`
- `developer-experience-automator-principal`
- `developer-experience-automator-forensic`
- `developer-experience-automator-pragmatic`
