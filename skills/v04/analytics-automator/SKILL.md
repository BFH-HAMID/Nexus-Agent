---
name: v04-analytics-automator
description: Automation procedure for analytics engineering (5 specialist
---

# Automation — Analytics Engineering

Applies to the 5 `analytics-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves metrics layer, semantic models, cohorts, funnels.
- You need a repeatable automation workflow grounded in dbt, metabase, sql.
- The outcome must be judged by metric parity, query latency, definition drift.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for metric parity and query latency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `dbt`: validate a change
- `metabase`: enforce a guardrail
- `sql`: produce evidence
- `looker`: enforce a guardrail
- `python`: inspect state

## Verification checklist

- [ ] `metric parity` checked against baseline
- [ ] `query latency` checked against baseline
- [ ] `definition drift` checked against baseline
- [ ] `test coverage` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `analytics-automator-lead`
- `analytics-automator-senior`
- `analytics-automator-principal`
- `analytics-automator-forensic`
- `analytics-automator-pragmatic`
