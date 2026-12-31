---
name: v04-reliability-documenter
description: Documentation procedure for site reliability (5 specialists)
---

# Documentation — Site Reliability

Applies to the 5 `reliability-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves error budgets, runbooks, chaos engineering, capacity planning.
- You need a repeatable documentation workflow grounded in pagerduty, chaos mesh, prometheus.
- The outcome must be judged by availability, toil hours, burn rate.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for availability and toil hours.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pagerduty`: produce evidence
- `chaos mesh`: inspect state
- `prometheus`: enforce a guardrail
- `kubectl`: validate a change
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

- `reliability-documenter-lead`
- `reliability-documenter-senior`
- `reliability-documenter-principal`
- `reliability-documenter-forensic`
- `reliability-documenter-pragmatic`
