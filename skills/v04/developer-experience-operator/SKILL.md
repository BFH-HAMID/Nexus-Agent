---
name: v04-developer-experience-operator
description: Operations procedure for developer experience (5 specialists
---

# Operations — Developer Experience

Applies to the 5 `developer-experience-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves CLI ergonomics, onboarding, templates, docs-as-code.
- You need a repeatable operations workflow grounded in typer, mkdocs, devcontainer.
- The outcome must be judged by time to first success, command errors, docs freshness.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for time to first success and command errors.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `typer`: validate a change
- `mkdocs`: produce evidence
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

- `developer-experience-operator-lead`
- `developer-experience-operator-senior`
- `developer-experience-operator-principal`
- `developer-experience-operator-forensic`
- `developer-experience-operator-pragmatic`
