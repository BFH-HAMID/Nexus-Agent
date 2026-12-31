---
name: v04-frontend-architecture-migrator
description: Migration procedure for frontend architecture (5 specialists
---

# Migration — Frontend Architecture

Applies to the 5 `frontend-architecture-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves component boundaries, state management, accessibility, bundling.
- You need a repeatable migration workflow grounded in react, next.js, vite.
- The outcome must be judged by LCP, INP, CLS.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for LCP and INP.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `react`: validate a change
- `next.js`: validate a change
- `vite`: enforce a guardrail
- `playwright`: produce evidence
- `axe`: produce evidence

## Verification checklist

- [ ] `LCP` checked against baseline
- [ ] `INP` checked against baseline
- [ ] `CLS` checked against baseline
- [ ] `bundle size` checked against baseline
- [ ] `a11y score` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `frontend-architecture-migrator-lead`
- `frontend-architecture-migrator-senior`
- `frontend-architecture-migrator-principal`
- `frontend-architecture-migrator-forensic`
- `frontend-architecture-migrator-pragmatic`
