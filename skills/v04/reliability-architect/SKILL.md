---
name: v04-reliability-architect
description: Architecture procedure for site reliability (5 specialists)
---

# Architecture — Site Reliability

Applies to the 5 `reliability-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves error budgets, runbooks, chaos engineering, capacity planning.
- You need a repeatable architecture workflow grounded in pagerduty, chaos mesh, prometheus.
- The outcome must be judged by availability, toil hours, burn rate.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for availability and toil hours.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pagerduty`: validate a change
- `chaos mesh`: validate a change
- `prometheus`: inspect state
- `kubectl`: enforce a guardrail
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

- `reliability-architect-lead`
- `reliability-architect-senior`
- `reliability-architect-principal`
- `reliability-architect-forensic`
- `reliability-architect-pragmatic`
