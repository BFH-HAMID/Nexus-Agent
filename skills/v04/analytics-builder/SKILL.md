---
name: v04-analytics-builder
description: Implementation procedure for analytics engineering (5 specia
---

# Implementation — Analytics Engineering

Applies to the 5 `analytics-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves metrics layer, semantic models, cohorts, funnels.
- You need a repeatable implementation workflow grounded in dbt, metabase, sql.
- The outcome must be judged by metric parity, query latency, definition drift.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for metric parity and query latency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `dbt`: inspect state
- `metabase`: inspect state
- `sql`: enforce a guardrail
- `looker`: produce evidence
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

- `analytics-builder-lead`
- `analytics-builder-senior`
- `analytics-builder-principal`
- `analytics-builder-forensic`
- `analytics-builder-pragmatic`
