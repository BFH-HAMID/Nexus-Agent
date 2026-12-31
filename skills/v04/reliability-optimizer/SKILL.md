---
name: v04-reliability-optimizer
description: Performance procedure for site reliability (5 specialists)
---

# Performance — Site Reliability

Applies to the 5 `reliability-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves error budgets, runbooks, chaos engineering, capacity planning.
- You need a repeatable performance workflow grounded in pagerduty, chaos mesh, prometheus.
- The outcome must be judged by availability, toil hours, burn rate.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for availability and toil hours.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pagerduty`: enforce a guardrail
- `chaos mesh`: inspect state
- `prometheus`: enforce a guardrail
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

- `reliability-optimizer-lead`
- `reliability-optimizer-senior`
- `reliability-optimizer-principal`
- `reliability-optimizer-forensic`
- `reliability-optimizer-pragmatic`
