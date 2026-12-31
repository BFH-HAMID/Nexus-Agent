---
name: v04-frontend-architecture-tester
description: Test procedure for frontend architecture (5 specialists)
---

# Test — Frontend Architecture

Applies to the 5 `frontend-architecture-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves component boundaries, state management, accessibility, bundling.
- You need a repeatable test workflow grounded in react, next.js, vite.
- The outcome must be judged by LCP, INP, CLS.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for LCP and INP.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `react`: produce evidence
- `next.js`: validate a change
- `vite`: produce evidence
- `playwright`: enforce a guardrail
- `axe`: validate a change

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

- `frontend-architecture-tester-lead`
- `frontend-architecture-tester-senior`
- `frontend-architecture-tester-principal`
- `frontend-architecture-tester-forensic`
- `frontend-architecture-tester-pragmatic`
