---
name: v04-developer-experience-auditor
description: Compliance procedure for developer experience (5 specialists
---

# Compliance — Developer Experience

Applies to the 5 `developer-experience-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves CLI ergonomics, onboarding, templates, docs-as-code.
- You need a repeatable compliance workflow grounded in typer, mkdocs, devcontainer.
- The outcome must be judged by time to first success, command errors, docs freshness.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for time to first success and command errors.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `typer`: inspect state
- `mkdocs`: produce evidence
- `devcontainer`: inspect state
- `just`: produce evidence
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

- `developer-experience-auditor-lead`
- `developer-experience-auditor-senior`
- `developer-experience-auditor-principal`
- `developer-experience-auditor-forensic`
- `developer-experience-auditor-pragmatic`
