---
name: v04-data-engineering-debugger
description: Diagnostics procedure for data engineering (5 specialists)
---

# Diagnostics — Data Engineering

Applies to the 5 `data-engineering-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ETL, ELT, lakehouse, dbt.
- You need a repeatable diagnostics workflow grounded in airflow, dbt, spark.
- The outcome must be judged by freshness, row count drift, pipeline SLA.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for freshness and row count drift.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `airflow`: validate a change
- `dbt`: validate a change
- `spark`: inspect state
- `duckdb`: inspect state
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

- `data-engineering-debugger-lead`
- `data-engineering-debugger-senior`
- `data-engineering-debugger-principal`
- `data-engineering-debugger-forensic`
- `data-engineering-debugger-pragmatic`
