---
name: v04-analytics-debugger
description: Diagnostics procedure for analytics engineering (5 specialis
---

# Diagnostics — Analytics Engineering

Applies to the 5 `analytics-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves metrics layer, semantic models, cohorts, funnels.
- You need a repeatable diagnostics workflow grounded in dbt, metabase, sql.
- The outcome must be judged by metric parity, query latency, definition drift.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for metric parity and query latency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `dbt`: inspect state
- `metabase`: validate a change
- `sql`: produce evidence
- `looker`: validate a change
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

- `analytics-debugger-lead`
- `analytics-debugger-senior`
- `analytics-debugger-principal`
- `analytics-debugger-forensic`
- `analytics-debugger-pragmatic`
