---
name: v04-data-engineering-builder
description: Implementation procedure for data engineering (5 specialists
---

# Implementation — Data Engineering

Applies to the 5 `data-engineering-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ETL, ELT, lakehouse, dbt.
- You need a repeatable implementation workflow grounded in airflow, dbt, spark.
- The outcome must be judged by freshness, row count drift, pipeline SLA.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for freshness and row count drift.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `airflow`: validate a change
- `dbt`: validate a change
- `spark`: produce evidence
- `duckdb`: validate a change
- `great expectations`: produce evidence

## Verification checklist

- [ ] `freshness` checked against baseline
- [ ] `row count drift` checked against baseline
- [ ] `pipeline SLA` checked against baseline
- [ ] `storage cost` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `data-engineering-builder-lead`
- `data-engineering-builder-senior`
- `data-engineering-builder-principal`
- `data-engineering-builder-forensic`
- `data-engineering-builder-pragmatic`
