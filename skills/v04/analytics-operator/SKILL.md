---
name: v04-analytics-operator
description: Operations procedure for analytics engineering (5 specialist
---

# Operations — Analytics Engineering

Applies to the 5 `analytics-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves metrics layer, semantic models, cohorts, funnels.
- You need a repeatable operations workflow grounded in dbt, metabase, sql.
- The outcome must be judged by metric parity, query latency, definition drift.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for metric parity and query latency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `dbt`: inspect state
- `metabase`: enforce a guardrail
- `sql`: inspect state
- `looker`: validate a change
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

- `analytics-operator-lead`
- `analytics-operator-senior`
- `analytics-operator-principal`
- `analytics-operator-forensic`
- `analytics-operator-pragmatic`
