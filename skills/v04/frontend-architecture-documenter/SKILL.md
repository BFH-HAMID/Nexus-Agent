---
name: v04-frontend-architecture-documenter
description: Documentation procedure for frontend architecture (5 special
---

# Documentation — Frontend Architecture

Applies to the 5 `frontend-architecture-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves component boundaries, state management, accessibility, bundling.
- You need a repeatable documentation workflow grounded in react, next.js, vite.
- The outcome must be judged by LCP, INP, CLS.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for LCP and INP.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `react`: inspect state
- `next.js`: inspect state
- `vite`: enforce a guardrail
- `playwright`: produce evidence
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

- `frontend-architecture-documenter-lead`
- `frontend-architecture-documenter-senior`
- `frontend-architecture-documenter-principal`
- `frontend-architecture-documenter-forensic`
- `frontend-architecture-documenter-pragmatic`
