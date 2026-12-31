---
name: v04-analytics-hardener
description: Hardening procedure for analytics engineering (5 specialists
---

# Hardening — Analytics Engineering

Applies to the 5 `analytics-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves metrics layer, semantic models, cohorts, funnels.
- You need a repeatable hardening workflow grounded in dbt, metabase, sql.
- The outcome must be judged by metric parity, query latency, definition drift.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for metric parity and query latency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `dbt`: produce evidence
- `metabase`: validate a change
- `sql`: validate a change
- `looker`: inspect state
- `python`: enforce a guardrail

## Verification checklist

- [ ] `metric parity` checked against baseline
- [ ] `query latency` checked against baseline
- [ ] `definition drift` checked against baseline
- [ ] `test coverage` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `analytics-hardener-lead`
- `analytics-hardener-senior`
- `analytics-hardener-principal`
- `analytics-hardener-forensic`
- `analytics-hardener-pragmatic`
