---
name: v04-developer-experience-architect
description: Architecture procedure for developer experience (5 specialis
---

# Architecture — Developer Experience

Applies to the 5 `developer-experience-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves CLI ergonomics, onboarding, templates, docs-as-code.
- You need a repeatable architecture workflow grounded in typer, mkdocs, devcontainer.
- The outcome must be judged by time to first success, command errors, docs freshness.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for time to first success and command errors.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `typer`: enforce a guardrail
- `mkdocs`: enforce a guardrail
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

- `developer-experience-architect-lead`
- `developer-experience-architect-senior`
- `developer-experience-architect-principal`
- `developer-experience-architect-forensic`
- `developer-experience-architect-pragmatic`
