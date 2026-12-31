---
name: v04-finance-ops-reviewer
description: Review procedure for fintech & finance ops (5 specialists)
---

# Review — FinTech & Finance Ops

Applies to the 5 `finance-ops-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ledgers, double entry, reconciliation, KYC.
- You need a repeatable review workflow grounded in python, sql, stripe.
- The outcome must be judged by reconciliation delta, settlement lag, audit trail.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
4. Record the measurement for reconciliation delta and settlement lag.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `python`: produce evidence
- `sql`: produce evidence
- `stripe`: enforce a guardrail
- `beancount`: enforce a guardrail
- `pandas`: inspect state

## Verification checklist

- [ ] `reconciliation delta` checked against baseline
- [ ] `settlement lag` checked against baseline
- [ ] `audit trail` checked against baseline
- [ ] `false positives` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `finance-ops-reviewer-lead`
- `finance-ops-reviewer-senior`
- `finance-ops-reviewer-principal`
- `finance-ops-reviewer-forensic`
- `finance-ops-reviewer-pragmatic`
