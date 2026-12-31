---
name: v04-data-engineering-optimizer
description: Performance procedure for data engineering (5 specialists)
---

# Performance — Data Engineering

Applies to the 5 `data-engineering-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ETL, ELT, lakehouse, dbt.
- You need a repeatable performance workflow grounded in airflow, dbt, spark.
- The outcome must be judged by freshness, row count drift, pipeline SLA.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for freshness and row count drift.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `airflow`: inspect state
- `dbt`: validate a change
- `spark`: enforce a guardrail
- `duckdb`: validate a change
- `great expectations`: validate a change

## Verification checklist

- [ ] `freshness` checked against baseline
- [ ] `row count drift` checked against baseline
- [ ] `pipeline SLA` checked against baseline
- [ ] `storage cost` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `data-engineering-optimizer-lead`
- `data-engineering-optimizer-senior`
- `data-engineering-optimizer-principal`
- `data-engineering-optimizer-forensic`
- `data-engineering-optimizer-pragmatic`
