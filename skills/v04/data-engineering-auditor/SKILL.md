---
name: v04-data-engineering-auditor
description: Compliance procedure for data engineering (5 specialists)
---

# Compliance — Data Engineering

Applies to the 5 `data-engineering-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ETL, ELT, lakehouse, dbt.
- You need a repeatable compliance workflow grounded in airflow, dbt, spark.
- The outcome must be judged by freshness, row count drift, pipeline SLA.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for freshness and row count drift.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `airflow`: enforce a guardrail
- `dbt`: validate a change
- `spark`: validate a change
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

- `data-engineering-auditor-lead`
- `data-engineering-auditor-senior`
- `data-engineering-auditor-principal`
- `data-engineering-auditor-forensic`
- `data-engineering-auditor-pragmatic`
