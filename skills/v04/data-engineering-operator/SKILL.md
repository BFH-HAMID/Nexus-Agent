---
name: v04-data-engineering-operator
description: Operations procedure for data engineering (5 specialists)
---

# Operations — Data Engineering

Applies to the 5 `data-engineering-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ETL, ELT, lakehouse, dbt.
- You need a repeatable operations workflow grounded in airflow, dbt, spark.
- The outcome must be judged by freshness, row count drift, pipeline SLA.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for freshness and row count drift.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `airflow`: validate a change
- `dbt`: inspect state
- `spark`: produce evidence
- `duckdb`: produce evidence
- `great expectations`: inspect state

## Verification checklist

- [ ] `freshness` checked against baseline
- [ ] `row count drift` checked against baseline
- [ ] `pipeline SLA` checked against baseline
- [ ] `storage cost` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `data-engineering-operator-lead`
- `data-engineering-operator-senior`
- `data-engineering-operator-principal`
- `data-engineering-operator-forensic`
- `data-engineering-operator-pragmatic`
