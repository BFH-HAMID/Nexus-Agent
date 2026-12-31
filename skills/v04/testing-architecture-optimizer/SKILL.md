---
name: v04-testing-architecture-optimizer
description: Performance procedure for testing architecture (5 specialist
---

# Performance — Testing Architecture

Applies to the 5 `testing-architecture-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves test pyramid, property testing, contract tests, fixtures.
- You need a repeatable performance workflow grounded in pytest, hypothesis, playwright.
- The outcome must be judged by mutation score, flake rate, coverage.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for mutation score and flake rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pytest`: enforce a guardrail
- `hypothesis`: validate a change
- `playwright`: enforce a guardrail
- `vitest`: enforce a guardrail
- `mutmut`: inspect state

## Verification checklist

- [ ] `mutation score` checked against baseline
- [ ] `flake rate` checked against baseline
- [ ] `coverage` checked against baseline
- [ ] `CI wall time` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `testing-architecture-optimizer-lead`
- `testing-architecture-optimizer-senior`
- `testing-architecture-optimizer-principal`
- `testing-architecture-optimizer-forensic`
- `testing-architecture-optimizer-pragmatic`
