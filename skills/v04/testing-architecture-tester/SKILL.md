---
name: v04-testing-architecture-tester
description: Test procedure for testing architecture (5 specialists)
---

# Test — Testing Architecture

Applies to the 5 `testing-architecture-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves test pyramid, property testing, contract tests, fixtures.
- You need a repeatable test workflow grounded in pytest, hypothesis, playwright.
- The outcome must be judged by mutation score, flake rate, coverage.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for mutation score and flake rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pytest`: validate a change
- `hypothesis`: validate a change
- `playwright`: validate a change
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

- `testing-architecture-tester-lead`
- `testing-architecture-tester-senior`
- `testing-architecture-tester-principal`
- `testing-architecture-tester-forensic`
- `testing-architecture-tester-pragmatic`
