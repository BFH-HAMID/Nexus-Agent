---
name: v04-reliability-debugger
description: Diagnostics procedure for site reliability (5 specialists)
---

# Diagnostics — Site Reliability

Applies to the 5 `reliability-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves error budgets, runbooks, chaos engineering, capacity planning.
- You need a repeatable diagnostics workflow grounded in pagerduty, chaos mesh, prometheus.
- The outcome must be judged by availability, toil hours, burn rate.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for availability and toil hours.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pagerduty`: validate a change
- `chaos mesh`: validate a change
- `prometheus`: produce evidence
- `kubectl`: produce evidence
- `terraform`: produce evidence

## Verification checklist

- [ ] `availability` checked against baseline
- [ ] `toil hours` checked against baseline
- [ ] `burn rate` checked against baseline
- [ ] `change failure rate` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `reliability-debugger-lead`
- `reliability-debugger-senior`
- `reliability-debugger-principal`
- `reliability-debugger-forensic`
- `reliability-debugger-pragmatic`
