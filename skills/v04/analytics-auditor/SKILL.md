---
name: v04-analytics-auditor
description: Compliance procedure for analytics engineering (5 specialist
---

# Compliance — Analytics Engineering

Applies to the 5 `analytics-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves metrics layer, semantic models, cohorts, funnels.
- You need a repeatable compliance workflow grounded in dbt, metabase, sql.
- The outcome must be judged by metric parity, query latency, definition drift.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for metric parity and query latency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `dbt`: validate a change
- `metabase`: produce evidence
- `sql`: validate a change
- `looker`: enforce a guardrail
- `python`: validate a change

## Verification checklist

- [ ] `metric parity` checked against baseline
- [ ] `query latency` checked against baseline
- [ ] `definition drift` checked against baseline
- [ ] `test coverage` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `analytics-auditor-lead`
- `analytics-auditor-senior`
- `analytics-auditor-principal`
- `analytics-auditor-forensic`
- `analytics-auditor-pragmatic`
