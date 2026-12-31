---
name: v04-testing-architecture-debugger
description: Diagnostics procedure for testing architecture (5 specialist
---

# Diagnostics — Testing Architecture

Applies to the 5 `testing-architecture-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves test pyramid, property testing, contract tests, fixtures.
- You need a repeatable diagnostics workflow grounded in pytest, hypothesis, playwright.
- The outcome must be judged by mutation score, flake rate, coverage.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for mutation score and flake rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pytest`: inspect state
- `hypothesis`: produce evidence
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

- `testing-architecture-debugger-lead`
- `testing-architecture-debugger-senior`
- `testing-architecture-debugger-principal`
- `testing-architecture-debugger-forensic`
- `testing-architecture-debugger-pragmatic`
