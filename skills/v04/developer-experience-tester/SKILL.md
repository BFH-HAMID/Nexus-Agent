---
name: v04-developer-experience-tester
description: Test procedure for developer experience (5 specialists)
---

# Test — Developer Experience

Applies to the 5 `developer-experience-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves CLI ergonomics, onboarding, templates, docs-as-code.
- You need a repeatable test workflow grounded in typer, mkdocs, devcontainer.
- The outcome must be judged by time to first success, command errors, docs freshness.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for time to first success and command errors.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `typer`: inspect state
- `mkdocs`: enforce a guardrail
- `devcontainer`: enforce a guardrail
- `just`: enforce a guardrail
- `pre-commit`: produce evidence

## Verification checklist

- [ ] `time to first success` checked against baseline
- [ ] `command errors` checked against baseline
- [ ] `docs freshness` checked against baseline
- [ ] `setup steps` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `developer-experience-tester-lead`
- `developer-experience-tester-senior`
- `developer-experience-tester-principal`
- `developer-experience-tester-forensic`
- `developer-experience-tester-pragmatic`
