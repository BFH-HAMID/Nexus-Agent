---
name: v04-testing-architecture-architect
description: Architecture procedure for testing architecture (5 specialis
---

# Architecture — Testing Architecture

Applies to the 5 `testing-architecture-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves test pyramid, property testing, contract tests, fixtures.
- You need a repeatable architecture workflow grounded in pytest, hypothesis, playwright.
- The outcome must be judged by mutation score, flake rate, coverage.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for mutation score and flake rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pytest`: validate a change
- `hypothesis`: produce evidence
- `playwright`: inspect state
- `vitest`: produce evidence
- `mutmut`: validate a change

## Verification checklist

- [ ] `mutation score` checked against baseline
- [ ] `flake rate` checked against baseline
- [ ] `coverage` checked against baseline
- [ ] `CI wall time` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `testing-architecture-architect-lead`
- `testing-architecture-architect-senior`
- `testing-architecture-architect-principal`
- `testing-architecture-architect-forensic`
- `testing-architecture-architect-pragmatic`
