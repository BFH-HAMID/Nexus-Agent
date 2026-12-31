---
name: v04-testing-architecture-reviewer
description: Review procedure for testing architecture (5 specialists)
---

# Review — Testing Architecture

Applies to the 5 `testing-architecture-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves test pyramid, property testing, contract tests, fixtures.
- You need a repeatable review workflow grounded in pytest, hypothesis, playwright.
- The outcome must be judged by mutation score, flake rate, coverage.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
4. Record the measurement for mutation score and flake rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pytest`: enforce a guardrail
- `hypothesis`: produce evidence
- `playwright`: validate a change
- `vitest`: inspect state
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

- `testing-architecture-reviewer-lead`
- `testing-architecture-reviewer-senior`
- `testing-architecture-reviewer-principal`
- `testing-architecture-reviewer-forensic`
- `testing-architecture-reviewer-pragmatic`
