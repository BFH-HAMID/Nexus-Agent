---
name: v04-testing-architecture-automator
description: Automation procedure for testing architecture (5 specialists
---

# Automation — Testing Architecture

Applies to the 5 `testing-architecture-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves test pyramid, property testing, contract tests, fixtures.
- You need a repeatable automation workflow grounded in pytest, hypothesis, playwright.
- The outcome must be judged by mutation score, flake rate, coverage.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for mutation score and flake rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pytest`: inspect state
- `hypothesis`: produce evidence
- `playwright`: inspect state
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

- `testing-architecture-automator-lead`
- `testing-architecture-automator-senior`
- `testing-architecture-automator-principal`
- `testing-architecture-automator-forensic`
- `testing-architecture-automator-pragmatic`
