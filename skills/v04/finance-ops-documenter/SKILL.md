---
name: v04-finance-ops-documenter
description: Documentation procedure for fintech & finance ops (5 special
---

# Documentation — FinTech & Finance Ops

Applies to the 5 `finance-ops-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ledgers, double entry, reconciliation, KYC.
- You need a repeatable documentation workflow grounded in python, sql, stripe.
- The outcome must be judged by reconciliation delta, settlement lag, audit trail.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for reconciliation delta and settlement lag.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `python`: enforce a guardrail
- `sql`: produce evidence
- `stripe`: inspect state
- `beancount`: enforce a guardrail
- `pandas`: produce evidence

## Verification checklist

- [ ] `reconciliation delta` checked against baseline
- [ ] `settlement lag` checked against baseline
- [ ] `audit trail` checked against baseline
- [ ] `false positives` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `finance-ops-documenter-lead`
- `finance-ops-documenter-senior`
- `finance-ops-documenter-principal`
- `finance-ops-documenter-forensic`
- `finance-ops-documenter-pragmatic`
