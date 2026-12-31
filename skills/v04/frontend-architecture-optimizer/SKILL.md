---
name: v04-frontend-architecture-optimizer
description: Performance procedure for frontend architecture (5 specialis
---

# Performance — Frontend Architecture

Applies to the 5 `frontend-architecture-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves component boundaries, state management, accessibility, bundling.
- You need a repeatable performance workflow grounded in react, next.js, vite.
- The outcome must be judged by LCP, INP, CLS.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for LCP and INP.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `react`: inspect state
- `next.js`: inspect state
- `vite`: produce evidence
- `playwright`: validate a change
- `axe`: inspect state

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

- `frontend-architecture-optimizer-lead`
- `frontend-architecture-optimizer-senior`
- `frontend-architecture-optimizer-principal`
- `frontend-architecture-optimizer-forensic`
- `frontend-architecture-optimizer-pragmatic`
