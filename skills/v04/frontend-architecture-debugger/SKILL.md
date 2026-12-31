---
name: v04-frontend-architecture-debugger
description: Diagnostics procedure for frontend architecture (5 specialis
---

# Diagnostics — Frontend Architecture

Applies to the 5 `frontend-architecture-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves component boundaries, state management, accessibility, bundling.
- You need a repeatable diagnostics workflow grounded in react, next.js, vite.
- The outcome must be judged by LCP, INP, CLS.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for LCP and INP.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `react`: validate a change
- `next.js`: enforce a guardrail
- `vite`: produce evidence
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

- `frontend-architecture-debugger-lead`
- `frontend-architecture-debugger-senior`
- `frontend-architecture-debugger-principal`
- `frontend-architecture-debugger-forensic`
- `frontend-architecture-debugger-pragmatic`
