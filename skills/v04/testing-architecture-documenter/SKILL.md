---
name: v04-testing-architecture-documenter
description: Documentation procedure for testing architecture (5 speciali
---

# Documentation — Testing Architecture

Applies to the 5 `testing-architecture-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves test pyramid, property testing, contract tests, fixtures.
- You need a repeatable documentation workflow grounded in pytest, hypothesis, playwright.
- The outcome must be judged by mutation score, flake rate, coverage.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for mutation score and flake rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pytest`: enforce a guardrail
- `hypothesis`: inspect state
- `playwright`: validate a change
- `vitest`: validate a change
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

- `testing-architecture-documenter-lead`
- `testing-architecture-documenter-senior`
- `testing-architecture-documenter-principal`
- `testing-architecture-documenter-forensic`
- `testing-architecture-documenter-pragmatic`
