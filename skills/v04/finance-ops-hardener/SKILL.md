---
name: v04-finance-ops-hardener
description: Hardening procedure for fintech & finance ops (5 specialists
---

# Hardening — FinTech & Finance Ops

Applies to the 5 `finance-ops-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ledgers, double entry, reconciliation, KYC.
- You need a repeatable hardening workflow grounded in python, sql, stripe.
- The outcome must be judged by reconciliation delta, settlement lag, audit trail.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for reconciliation delta and settlement lag.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `python`: validate a change
- `sql`: inspect state
- `stripe`: enforce a guardrail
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

- `finance-ops-hardener-lead`
- `finance-ops-hardener-senior`
- `finance-ops-hardener-principal`
- `finance-ops-hardener-forensic`
- `finance-ops-hardener-pragmatic`
