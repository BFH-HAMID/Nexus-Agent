---
name: v04-reliability-tester
description: Test procedure for site reliability (5 specialists)
---

# Test — Site Reliability

Applies to the 5 `reliability-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves error budgets, runbooks, chaos engineering, capacity planning.
- You need a repeatable test workflow grounded in pagerduty, chaos mesh, prometheus.
- The outcome must be judged by availability, toil hours, burn rate.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for availability and toil hours.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pagerduty`: inspect state
- `chaos mesh`: enforce a guardrail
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

- `reliability-tester-lead`
- `reliability-tester-senior`
- `reliability-tester-principal`
- `reliability-tester-forensic`
- `reliability-tester-pragmatic`
