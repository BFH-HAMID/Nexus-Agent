---
name: v04-frontend-architecture-operator
description: Operations procedure for frontend architecture (5 specialist
---

# Operations — Frontend Architecture

Applies to the 5 `frontend-architecture-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves component boundaries, state management, accessibility, bundling.
- You need a repeatable operations workflow grounded in react, next.js, vite.
- The outcome must be judged by LCP, INP, CLS.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for LCP and INP.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `react`: produce evidence
- `next.js`: validate a change
- `vite`: enforce a guardrail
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

- `frontend-architecture-operator-lead`
- `frontend-architecture-operator-senior`
- `frontend-architecture-operator-principal`
- `frontend-architecture-operator-forensic`
- `frontend-architecture-operator-pragmatic`
