---
name: v04-reliability-reviewer
description: Review procedure for site reliability (5 specialists)
---

# Review — Site Reliability

Applies to the 5 `reliability-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves error budgets, runbooks, chaos engineering, capacity planning.
- You need a repeatable review workflow grounded in pagerduty, chaos mesh, prometheus.
- The outcome must be judged by availability, toil hours, burn rate.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
4. Record the measurement for availability and toil hours.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pagerduty`: produce evidence
- `chaos mesh`: enforce a guardrail
- `prometheus`: enforce a guardrail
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

- `reliability-reviewer-lead`
- `reliability-reviewer-senior`
- `reliability-reviewer-principal`
- `reliability-reviewer-forensic`
- `reliability-reviewer-pragmatic`
