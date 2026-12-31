---
name: v04-testing-architecture-builder
description: Implementation procedure for testing architecture (5 special
---

# Implementation — Testing Architecture

Applies to the 5 `testing-architecture-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves test pyramid, property testing, contract tests, fixtures.
- You need a repeatable implementation workflow grounded in pytest, hypothesis, playwright.
- The outcome must be judged by mutation score, flake rate, coverage.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for mutation score and flake rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pytest`: enforce a guardrail
- `hypothesis`: produce evidence
- `playwright`: produce evidence
- `vitest`: inspect state
- `mutmut`: enforce a guardrail

## Verification checklist

- [ ] `mutation score` checked against baseline
- [ ] `flake rate` checked against baseline
- [ ] `coverage` checked against baseline
- [ ] `CI wall time` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `testing-architecture-builder-lead`
- `testing-architecture-builder-senior`
- `testing-architecture-builder-principal`
- `testing-architecture-builder-forensic`
- `testing-architecture-builder-pragmatic`
