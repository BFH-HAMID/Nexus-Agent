---
name: v04-finance-ops-builder
description: Implementation procedure for fintech & finance ops (5 specia
---

# Implementation — FinTech & Finance Ops

Applies to the 5 `finance-ops-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ledgers, double entry, reconciliation, KYC.
- You need a repeatable implementation workflow grounded in python, sql, stripe.
- The outcome must be judged by reconciliation delta, settlement lag, audit trail.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for reconciliation delta and settlement lag.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `python`: inspect state
- `sql`: produce evidence
- `stripe`: produce evidence
- `beancount`: validate a change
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

- `finance-ops-builder-lead`
- `finance-ops-builder-senior`
- `finance-ops-builder-principal`
- `finance-ops-builder-forensic`
- `finance-ops-builder-pragmatic`
