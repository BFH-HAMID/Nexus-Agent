---
name: v04-finance-ops-architect
description: Architecture procedure for fintech & finance ops (5 speciali
---

# Architecture — FinTech & Finance Ops

Applies to the 5 `finance-ops-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ledgers, double entry, reconciliation, KYC.
- You need a repeatable architecture workflow grounded in python, sql, stripe.
- The outcome must be judged by reconciliation delta, settlement lag, audit trail.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for reconciliation delta and settlement lag.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `python`: validate a change
- `sql`: inspect state
- `stripe`: produce evidence
- `beancount`: enforce a guardrail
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

- `finance-ops-architect-lead`
- `finance-ops-architect-senior`
- `finance-ops-architect-principal`
- `finance-ops-architect-forensic`
- `finance-ops-architect-pragmatic`
