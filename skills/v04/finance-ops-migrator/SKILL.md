---
name: v04-finance-ops-migrator
description: Migration procedure for fintech & finance ops (5 specialists
---

# Migration — FinTech & Finance Ops

Applies to the 5 `finance-ops-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ledgers, double entry, reconciliation, KYC.
- You need a repeatable migration workflow grounded in python, sql, stripe.
- The outcome must be judged by reconciliation delta, settlement lag, audit trail.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for reconciliation delta and settlement lag.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `python`: produce evidence
- `sql`: enforce a guardrail
- `stripe`: inspect state
- `beancount`: validate a change
- `pandas`: enforce a guardrail

## Verification checklist

- [ ] `reconciliation delta` checked against baseline
- [ ] `settlement lag` checked against baseline
- [ ] `audit trail` checked against baseline
- [ ] `false positives` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `finance-ops-migrator-lead`
- `finance-ops-migrator-senior`
- `finance-ops-migrator-principal`
- `finance-ops-migrator-forensic`
- `finance-ops-migrator-pragmatic`
