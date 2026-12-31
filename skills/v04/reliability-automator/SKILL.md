---
name: v04-reliability-automator
description: Automation procedure for site reliability (5 specialists)
---

# Automation — Site Reliability

Applies to the 5 `reliability-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves error budgets, runbooks, chaos engineering, capacity planning.
- You need a repeatable automation workflow grounded in pagerduty, chaos mesh, prometheus.
- The outcome must be judged by availability, toil hours, burn rate.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for availability and toil hours.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pagerduty`: produce evidence
- `chaos mesh`: produce evidence
- `prometheus`: enforce a guardrail
- `kubectl`: enforce a guardrail
- `terraform`: enforce a guardrail

## Verification checklist

- [ ] `availability` checked against baseline
- [ ] `toil hours` checked against baseline
- [ ] `burn rate` checked against baseline
- [ ] `change failure rate` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `reliability-automator-lead`
- `reliability-automator-senior`
- `reliability-automator-principal`
- `reliability-automator-forensic`
- `reliability-automator-pragmatic`
