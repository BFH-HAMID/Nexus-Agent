---
name: v04-analytics-documenter
description: Documentation procedure for analytics engineering (5 special
---

# Documentation — Analytics Engineering

Applies to the 5 `analytics-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves metrics layer, semantic models, cohorts, funnels.
- You need a repeatable documentation workflow grounded in dbt, metabase, sql.
- The outcome must be judged by metric parity, query latency, definition drift.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for metric parity and query latency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `dbt`: produce evidence
- `metabase`: enforce a guardrail
- `sql`: enforce a guardrail
- `looker`: validate a change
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

- `analytics-documenter-lead`
- `analytics-documenter-senior`
- `analytics-documenter-principal`
- `analytics-documenter-forensic`
- `analytics-documenter-pragmatic`
