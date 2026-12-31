---
name: v04-reliability-auditor
description: Compliance procedure for site reliability (5 specialists)
---

# Compliance — Site Reliability

Applies to the 5 `reliability-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves error budgets, runbooks, chaos engineering, capacity planning.
- You need a repeatable compliance workflow grounded in pagerduty, chaos mesh, prometheus.
- The outcome must be judged by availability, toil hours, burn rate.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for availability and toil hours.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pagerduty`: inspect state
- `chaos mesh`: validate a change
- `prometheus`: produce evidence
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

- `reliability-auditor-lead`
- `reliability-auditor-senior`
- `reliability-auditor-principal`
- `reliability-auditor-forensic`
- `reliability-auditor-pragmatic`
