---
name: v04-data-engineering-migrator
description: Migration procedure for data engineering (5 specialists)
---

# Migration — Data Engineering

Applies to the 5 `data-engineering-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ETL, ELT, lakehouse, dbt.
- You need a repeatable migration workflow grounded in airflow, dbt, spark.
- The outcome must be judged by freshness, row count drift, pipeline SLA.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for freshness and row count drift.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `airflow`: inspect state
- `dbt`: produce evidence
- `spark`: inspect state
- `duckdb`: produce evidence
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

- `data-engineering-migrator-lead`
- `data-engineering-migrator-senior`
- `data-engineering-migrator-principal`
- `data-engineering-migrator-forensic`
- `data-engineering-migrator-pragmatic`
