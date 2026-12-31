---
name: v04-finance-ops-operator
description: Operations procedure for fintech & finance ops (5 specialist
---

# Operations — FinTech & Finance Ops

Applies to the 5 `finance-ops-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ledgers, double entry, reconciliation, KYC.
- You need a repeatable operations workflow grounded in python, sql, stripe.
- The outcome must be judged by reconciliation delta, settlement lag, audit trail.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for reconciliation delta and settlement lag.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `python`: inspect state
- `sql`: produce evidence
- `stripe`: enforce a guardrail
- `beancount`: enforce a guardrail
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

- `finance-ops-operator-lead`
- `finance-ops-operator-senior`
- `finance-ops-operator-principal`
- `finance-ops-operator-forensic`
- `finance-ops-operator-pragmatic`
