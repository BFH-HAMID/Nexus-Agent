---
name: v04-developer-experience-hardener
description: Hardening procedure for developer experience (5 specialists)
---

# Hardening — Developer Experience

Applies to the 5 `developer-experience-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves CLI ergonomics, onboarding, templates, docs-as-code.
- You need a repeatable hardening workflow grounded in typer, mkdocs, devcontainer.
- The outcome must be judged by time to first success, command errors, docs freshness.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for time to first success and command errors.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `typer`: inspect state
- `mkdocs`: inspect state
- `devcontainer`: inspect state
- `just`: inspect state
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

- `developer-experience-hardener-lead`
- `developer-experience-hardener-senior`
- `developer-experience-hardener-principal`
- `developer-experience-hardener-forensic`
- `developer-experience-hardener-pragmatic`
