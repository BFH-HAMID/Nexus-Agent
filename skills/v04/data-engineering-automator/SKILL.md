---
name: v04-data-engineering-automator
description: Automation procedure for data engineering (5 specialists)
---

# Automation — Data Engineering

Applies to the 5 `data-engineering-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ETL, ELT, lakehouse, dbt.
- You need a repeatable automation workflow grounded in airflow, dbt, spark.
- The outcome must be judged by freshness, row count drift, pipeline SLA.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for freshness and row count drift.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `airflow`: inspect state
- `dbt`: inspect state
- `spark`: validate a change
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

- `data-engineering-automator-lead`
- `data-engineering-automator-senior`
- `data-engineering-automator-principal`
- `data-engineering-automator-forensic`
- `data-engineering-automator-pragmatic`
