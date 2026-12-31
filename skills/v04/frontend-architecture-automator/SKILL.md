---
name: v04-frontend-architecture-automator
description: Automation procedure for frontend architecture (5 specialist
---

# Automation — Frontend Architecture

Applies to the 5 `frontend-architecture-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves component boundaries, state management, accessibility, bundling.
- You need a repeatable automation workflow grounded in react, next.js, vite.
- The outcome must be judged by LCP, INP, CLS.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for LCP and INP.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `react`: inspect state
- `next.js`: inspect state
- `vite`: validate a change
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

- `frontend-architecture-automator-lead`
- `frontend-architecture-automator-senior`
- `frontend-architecture-automator-principal`
- `frontend-architecture-automator-forensic`
- `frontend-architecture-automator-pragmatic`
