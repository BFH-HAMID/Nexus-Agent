---
name: v04-developer-experience-debugger
description: Diagnostics procedure for developer experience (5 specialist
---

# Diagnostics — Developer Experience

Applies to the 5 `developer-experience-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves CLI ergonomics, onboarding, templates, docs-as-code.
- You need a repeatable diagnostics workflow grounded in typer, mkdocs, devcontainer.
- The outcome must be judged by time to first success, command errors, docs freshness.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for time to first success and command errors.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `typer`: produce evidence
- `mkdocs`: validate a change
- `devcontainer`: enforce a guardrail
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

- `developer-experience-debugger-lead`
- `developer-experience-debugger-senior`
- `developer-experience-debugger-principal`
- `developer-experience-debugger-forensic`
- `developer-experience-debugger-pragmatic`
