---
name: v04-analytics-migrator
description: Migration procedure for analytics engineering (5 specialists
---

# Migration — Analytics Engineering

Applies to the 5 `analytics-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves metrics layer, semantic models, cohorts, funnels.
- You need a repeatable migration workflow grounded in dbt, metabase, sql.
- The outcome must be judged by metric parity, query latency, definition drift.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for metric parity and query latency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `dbt`: inspect state
- `metabase`: inspect state
- `sql`: inspect state
- `looker`: validate a change
- `python`: produce evidence

## Verification checklist

- [ ] `metric parity` checked against baseline
- [ ] `query latency` checked against baseline
- [ ] `definition drift` checked against baseline
- [ ] `test coverage` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `analytics-migrator-lead`
- `analytics-migrator-senior`
- `analytics-migrator-principal`
- `analytics-migrator-forensic`
- `analytics-migrator-pragmatic`
