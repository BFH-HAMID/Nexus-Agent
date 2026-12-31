---
name: v04-analytics-tester
description: Test procedure for analytics engineering (5 specialists)
---

# Test — Analytics Engineering

Applies to the 5 `analytics-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves metrics layer, semantic models, cohorts, funnels.
- You need a repeatable test workflow grounded in dbt, metabase, sql.
- The outcome must be judged by metric parity, query latency, definition drift.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for metric parity and query latency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `dbt`: validate a change
- `metabase`: inspect state
- `sql`: validate a change
- `looker`: enforce a guardrail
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

- `analytics-tester-lead`
- `analytics-tester-senior`
- `analytics-tester-principal`
- `analytics-tester-forensic`
- `analytics-tester-pragmatic`
