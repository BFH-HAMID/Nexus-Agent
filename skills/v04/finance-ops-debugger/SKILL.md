---
name: v04-finance-ops-debugger
description: Diagnostics procedure for fintech & finance ops (5 specialis
---

# Diagnostics — FinTech & Finance Ops

Applies to the 5 `finance-ops-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ledgers, double entry, reconciliation, KYC.
- You need a repeatable diagnostics workflow grounded in python, sql, stripe.
- The outcome must be judged by reconciliation delta, settlement lag, audit trail.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for reconciliation delta and settlement lag.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `python`: produce evidence
- `sql`: inspect state
- `stripe`: validate a change
- `beancount`: inspect state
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

- `finance-ops-debugger-lead`
- `finance-ops-debugger-senior`
- `finance-ops-debugger-principal`
- `finance-ops-debugger-forensic`
- `finance-ops-debugger-pragmatic`
