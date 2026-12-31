---
name: v04-reliability-builder
description: Implementation procedure for site reliability (5 specialists
---

# Implementation — Site Reliability

Applies to the 5 `reliability-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves error budgets, runbooks, chaos engineering, capacity planning.
- You need a repeatable implementation workflow grounded in pagerduty, chaos mesh, prometheus.
- The outcome must be judged by availability, toil hours, burn rate.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for availability and toil hours.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pagerduty`: inspect state
- `chaos mesh`: produce evidence
- `prometheus`: inspect state
- `kubectl`: inspect state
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

- `reliability-builder-lead`
- `reliability-builder-senior`
- `reliability-builder-principal`
- `reliability-builder-forensic`
- `reliability-builder-pragmatic`
