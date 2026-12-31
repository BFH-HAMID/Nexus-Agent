---
name: v04-reliability-hardener
description: Hardening procedure for site reliability (5 specialists)
---

# Hardening — Site Reliability

Applies to the 5 `reliability-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves error budgets, runbooks, chaos engineering, capacity planning.
- You need a repeatable hardening workflow grounded in pagerduty, chaos mesh, prometheus.
- The outcome must be judged by availability, toil hours, burn rate.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for availability and toil hours.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `pagerduty`: inspect state
- `chaos mesh`: produce evidence
- `prometheus`: inspect state
- `kubectl`: enforce a guardrail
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

- `reliability-hardener-lead`
- `reliability-hardener-senior`
- `reliability-hardener-principal`
- `reliability-hardener-forensic`
- `reliability-hardener-pragmatic`
