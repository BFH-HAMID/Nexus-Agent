---
name: v04-reliability-operator
description: Operations procedure for site reliability (5 specialists)
---

# Operations — Site Reliability

Applies to the 5 `reliability-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves error budgets, runbooks, chaos engineering, capacity planning.
- You need a repeatable operations workflow grounded in pagerduty, chaos mesh, prometheus.
- The outcome must be judged by availability, toil hours, burn rate.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for availability and toil hours.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pagerduty`: inspect state
- `chaos mesh`: produce evidence
- `prometheus`: validate a change
- `kubectl`: produce evidence
- `terraform`: validate a change

## Verification checklist

- [ ] `availability` checked against baseline
- [ ] `toil hours` checked against baseline
- [ ] `burn rate` checked against baseline
- [ ] `change failure rate` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `reliability-operator-lead`
- `reliability-operator-senior`
- `reliability-operator-principal`
- `reliability-operator-forensic`
- `reliability-operator-pragmatic`
