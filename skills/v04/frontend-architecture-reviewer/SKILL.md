---
name: v04-frontend-architecture-reviewer
description: Review procedure for frontend architecture (5 specialists)
---

# Review — Frontend Architecture

Applies to the 5 `frontend-architecture-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves component boundaries, state management, accessibility, bundling.
- You need a repeatable review workflow grounded in react, next.js, vite.
- The outcome must be judged by LCP, INP, CLS.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
4. Record the measurement for LCP and INP.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `react`: produce evidence
- `next.js`: enforce a guardrail
- `vite`: inspect state
- `playwright`: inspect state
- `axe`: enforce a guardrail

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

- `frontend-architecture-reviewer-lead`
- `frontend-architecture-reviewer-senior`
- `frontend-architecture-reviewer-principal`
- `frontend-architecture-reviewer-forensic`
- `frontend-architecture-reviewer-pragmatic`
