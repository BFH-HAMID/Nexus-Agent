---
name: v04-analytics-reviewer
description: Review procedure for analytics engineering (5 specialists)
---

# Review — Analytics Engineering

Applies to the 5 `analytics-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves metrics layer, semantic models, cohorts, funnels.
- You need a repeatable review workflow grounded in dbt, metabase, sql.
- The outcome must be judged by metric parity, query latency, definition drift.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
4. Record the measurement for metric parity and query latency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `dbt`: produce evidence
- `metabase`: inspect state
- `sql`: inspect state
- `looker`: inspect state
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

- `analytics-reviewer-lead`
- `analytics-reviewer-senior`
- `analytics-reviewer-principal`
- `analytics-reviewer-forensic`
- `analytics-reviewer-pragmatic`
