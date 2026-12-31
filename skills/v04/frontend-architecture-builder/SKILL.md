---
name: v04-frontend-architecture-builder
description: Implementation procedure for frontend architecture (5 specia
---

# Implementation — Frontend Architecture

Applies to the 5 `frontend-architecture-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves component boundaries, state management, accessibility, bundling.
- You need a repeatable implementation workflow grounded in react, next.js, vite.
- The outcome must be judged by LCP, INP, CLS.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for LCP and INP.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `react`: inspect state
- `next.js`: produce evidence
- `vite`: inspect state
- `playwright`: produce evidence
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

- `frontend-architecture-builder-lead`
- `frontend-architecture-builder-senior`
- `frontend-architecture-builder-principal`
- `frontend-architecture-builder-forensic`
- `frontend-architecture-builder-pragmatic`
