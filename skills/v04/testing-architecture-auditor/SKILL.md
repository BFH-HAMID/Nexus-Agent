---
name: v04-testing-architecture-auditor
description: Compliance procedure for testing architecture (5 specialists
---

# Compliance — Testing Architecture

Applies to the 5 `testing-architecture-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves test pyramid, property testing, contract tests, fixtures.
- You need a repeatable compliance workflow grounded in pytest, hypothesis, playwright.
- The outcome must be judged by mutation score, flake rate, coverage.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for mutation score and flake rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pytest`: produce evidence
- `hypothesis`: produce evidence
- `playwright`: produce evidence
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

- `testing-architecture-auditor-lead`
- `testing-architecture-auditor-senior`
- `testing-architecture-auditor-principal`
- `testing-architecture-auditor-forensic`
- `testing-architecture-auditor-pragmatic`
