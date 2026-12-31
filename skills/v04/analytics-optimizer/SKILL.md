---
name: v04-analytics-optimizer
description: Performance procedure for analytics engineering (5 specialis
---

# Performance — Analytics Engineering

Applies to the 5 `analytics-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves metrics layer, semantic models, cohorts, funnels.
- You need a repeatable performance workflow grounded in dbt, metabase, sql.
- The outcome must be judged by metric parity, query latency, definition drift.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for metric parity and query latency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `dbt`: produce evidence
- `metabase`: enforce a guardrail
- `sql`: produce evidence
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

- `analytics-optimizer-lead`
- `analytics-optimizer-senior`
- `analytics-optimizer-principal`
- `analytics-optimizer-forensic`
- `analytics-optimizer-pragmatic`
