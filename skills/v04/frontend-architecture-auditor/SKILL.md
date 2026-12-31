---
name: v04-frontend-architecture-auditor
description: Compliance procedure for frontend architecture (5 specialist
---

# Compliance — Frontend Architecture

Applies to the 5 `frontend-architecture-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves component boundaries, state management, accessibility, bundling.
- You need a repeatable compliance workflow grounded in react, next.js, vite.
- The outcome must be judged by LCP, INP, CLS.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for LCP and INP.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `react`: inspect state
- `next.js`: produce evidence
- `vite`: validate a change
- `playwright`: validate a change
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

- `frontend-architecture-auditor-lead`
- `frontend-architecture-auditor-senior`
- `frontend-architecture-auditor-principal`
- `frontend-architecture-auditor-forensic`
- `frontend-architecture-auditor-pragmatic`
