---
name: v04-finance-ops-automator
description: Automation procedure for fintech & finance ops (5 specialist
---

# Automation — FinTech & Finance Ops

Applies to the 5 `finance-ops-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ledgers, double entry, reconciliation, KYC.
- You need a repeatable automation workflow grounded in python, sql, stripe.
- The outcome must be judged by reconciliation delta, settlement lag, audit trail.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for reconciliation delta and settlement lag.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `python`: produce evidence
- `sql`: enforce a guardrail
- `stripe`: enforce a guardrail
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

- `finance-ops-automator-lead`
- `finance-ops-automator-senior`
- `finance-ops-automator-principal`
- `finance-ops-automator-forensic`
- `finance-ops-automator-pragmatic`
