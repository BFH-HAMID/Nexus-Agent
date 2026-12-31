---
name: v04-testing-architecture-operator
description: Operations procedure for testing architecture (5 specialists
---

# Operations — Testing Architecture

Applies to the 5 `testing-architecture-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves test pyramid, property testing, contract tests, fixtures.
- You need a repeatable operations workflow grounded in pytest, hypothesis, playwright.
- The outcome must be judged by mutation score, flake rate, coverage.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for mutation score and flake rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pytest`: enforce a guardrail
- `hypothesis`: inspect state
- `playwright`: inspect state
- `vitest`: validate a change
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

- `testing-architecture-operator-lead`
- `testing-architecture-operator-senior`
- `testing-architecture-operator-principal`
- `testing-architecture-operator-forensic`
- `testing-architecture-operator-pragmatic`
