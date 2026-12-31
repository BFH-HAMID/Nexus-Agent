---
name: v04-frontend-architecture-architect
description: Architecture procedure for frontend architecture (5 speciali
---

# Architecture — Frontend Architecture

Applies to the 5 `frontend-architecture-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves component boundaries, state management, accessibility, bundling.
- You need a repeatable architecture workflow grounded in react, next.js, vite.
- The outcome must be judged by LCP, INP, CLS.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for LCP and INP.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `react`: inspect state
- `next.js`: inspect state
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

- `frontend-architecture-architect-lead`
- `frontend-architecture-architect-senior`
- `frontend-architecture-architect-principal`
- `frontend-architecture-architect-forensic`
- `frontend-architecture-architect-pragmatic`
