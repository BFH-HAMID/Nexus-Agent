---
name: v04-finance-ops-optimizer
description: Performance procedure for fintech & finance ops (5 specialis
---

# Performance — FinTech & Finance Ops

Applies to the 5 `finance-ops-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ledgers, double entry, reconciliation, KYC.
- You need a repeatable performance workflow grounded in python, sql, stripe.
- The outcome must be judged by reconciliation delta, settlement lag, audit trail.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for reconciliation delta and settlement lag.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `python`: produce evidence
- `sql`: produce evidence
- `stripe`: enforce a guardrail
- `beancount`: inspect state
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

- `finance-ops-optimizer-lead`
- `finance-ops-optimizer-senior`
- `finance-ops-optimizer-principal`
- `finance-ops-optimizer-forensic`
- `finance-ops-optimizer-pragmatic`
