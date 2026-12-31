---
name: v04-analytics-architect
description: Architecture procedure for analytics engineering (5 speciali
---

# Architecture — Analytics Engineering

Applies to the 5 `analytics-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves metrics layer, semantic models, cohorts, funnels.
- You need a repeatable architecture workflow grounded in dbt, metabase, sql.
- The outcome must be judged by metric parity, query latency, definition drift.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for metric parity and query latency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `dbt`: validate a change
- `metabase`: enforce a guardrail
- `sql`: produce evidence
- `looker`: produce evidence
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

- `analytics-architect-lead`
- `analytics-architect-senior`
- `analytics-architect-principal`
- `analytics-architect-forensic`
- `analytics-architect-pragmatic`
