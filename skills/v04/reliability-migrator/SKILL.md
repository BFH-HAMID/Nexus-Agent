---
name: v04-reliability-migrator
description: Migration procedure for site reliability (5 specialists)
---

# Migration — Site Reliability

Applies to the 5 `reliability-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves error budgets, runbooks, chaos engineering, capacity planning.
- You need a repeatable migration workflow grounded in pagerduty, chaos mesh, prometheus.
- The outcome must be judged by availability, toil hours, burn rate.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for availability and toil hours.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pagerduty`: inspect state
- `chaos mesh`: produce evidence
- `prometheus`: inspect state
- `kubectl`: inspect state
- `terraform`: inspect state

## Verification checklist

- [ ] `availability` checked against baseline
- [ ] `toil hours` checked against baseline
- [ ] `burn rate` checked against baseline
- [ ] `change failure rate` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `reliability-migrator-lead`
- `reliability-migrator-senior`
- `reliability-migrator-principal`
- `reliability-migrator-forensic`
- `reliability-migrator-pragmatic`
