---
name: v04-developer-experience-reviewer
description: Review procedure for developer experience (5 specialists)
---

# Review — Developer Experience

Applies to the 5 `developer-experience-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves CLI ergonomics, onboarding, templates, docs-as-code.
- You need a repeatable review workflow grounded in typer, mkdocs, devcontainer.
- The outcome must be judged by time to first success, command errors, docs freshness.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
4. Record the measurement for time to first success and command errors.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `typer`: produce evidence
- `mkdocs`: produce evidence
- `devcontainer`: validate a change
- `just`: validate a change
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

- `developer-experience-reviewer-lead`
- `developer-experience-reviewer-senior`
- `developer-experience-reviewer-principal`
- `developer-experience-reviewer-forensic`
- `developer-experience-reviewer-pragmatic`
