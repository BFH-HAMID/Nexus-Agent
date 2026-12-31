---
name: v04-testing-architecture-migrator
description: Migration procedure for testing architecture (5 specialists)
---

# Migration — Testing Architecture

Applies to the 5 `testing-architecture-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves test pyramid, property testing, contract tests, fixtures.
- You need a repeatable migration workflow grounded in pytest, hypothesis, playwright.
- The outcome must be judged by mutation score, flake rate, coverage.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for mutation score and flake rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pytest`: enforce a guardrail
- `hypothesis`: produce evidence
- `playwright`: validate a change
- `vitest`: produce evidence
- `mutmut`: produce evidence

## Verification checklist

- [ ] `mutation score` checked against baseline
- [ ] `flake rate` checked against baseline
- [ ] `coverage` checked against baseline
- [ ] `CI wall time` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `testing-architecture-migrator-lead`
- `testing-architecture-migrator-senior`
- `testing-architecture-migrator-principal`
- `testing-architecture-migrator-forensic`
- `testing-architecture-migrator-pragmatic`
