---
name: v04-finance-ops-auditor
description: Compliance procedure for fintech & finance ops (5 specialist
---

# Compliance — FinTech & Finance Ops

Applies to the 5 `finance-ops-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ledgers, double entry, reconciliation, KYC.
- You need a repeatable compliance workflow grounded in python, sql, stripe.
- The outcome must be judged by reconciliation delta, settlement lag, audit trail.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for reconciliation delta and settlement lag.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `python`: validate a change
- `sql`: validate a change
- `stripe`: validate a change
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

- `finance-ops-auditor-lead`
- `finance-ops-auditor-senior`
- `finance-ops-auditor-principal`
- `finance-ops-auditor-forensic`
- `finance-ops-auditor-pragmatic`
