---
name: v04-testing-architecture-hardener
description: Hardening procedure for testing architecture (5 specialists)
---

# Hardening — Testing Architecture

Applies to the 5 `testing-architecture-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves test pyramid, property testing, contract tests, fixtures.
- You need a repeatable hardening workflow grounded in pytest, hypothesis, playwright.
- The outcome must be judged by mutation score, flake rate, coverage.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for mutation score and flake rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pytest`: validate a change
- `hypothesis`: validate a change
- `playwright`: produce evidence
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

- `testing-architecture-hardener-lead`
- `testing-architecture-hardener-senior`
- `testing-architecture-hardener-principal`
- `testing-architecture-hardener-forensic`
- `testing-architecture-hardener-pragmatic`
