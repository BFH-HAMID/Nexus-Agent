---
name: v04-frontend-architecture-hardener
description: Hardening procedure for frontend architecture (5 specialists
---

# Hardening — Frontend Architecture

Applies to the 5 `frontend-architecture-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves component boundaries, state management, accessibility, bundling.
- You need a repeatable hardening workflow grounded in react, next.js, vite.
- The outcome must be judged by LCP, INP, CLS.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for LCP and INP.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `react`: produce evidence
- `next.js`: produce evidence
- `vite`: produce evidence
- `playwright`: inspect state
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

- `frontend-architecture-hardener-lead`
- `frontend-architecture-hardener-senior`
- `frontend-architecture-hardener-principal`
- `frontend-architecture-hardener-forensic`
- `frontend-architecture-hardener-pragmatic`
