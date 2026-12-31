---
name: v04-finance-ops-tester
description: Test procedure for fintech & finance ops (5 specialists)
---

# Test — FinTech & Finance Ops

Applies to the 5 `finance-ops-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ledgers, double entry, reconciliation, KYC.
- You need a repeatable test workflow grounded in python, sql, stripe.
- The outcome must be judged by reconciliation delta, settlement lag, audit trail.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for reconciliation delta and settlement lag.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `python`: produce evidence
- `sql`: produce evidence
- `stripe`: validate a change
- `beancount`: validate a change
- `pandas`: validate a change

## Verification checklist

- [ ] `reconciliation delta` checked against baseline
- [ ] `settlement lag` checked against baseline
- [ ] `audit trail` checked against baseline
- [ ] `false positives` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `finance-ops-tester-lead`
- `finance-ops-tester-senior`
- `finance-ops-tester-principal`
- `finance-ops-tester-forensic`
- `finance-ops-tester-pragmatic`
