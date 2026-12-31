---
name: v04-data-engineering-documenter
description: Documentation procedure for data engineering (5 specialists)
---

# Documentation — Data Engineering

Applies to the 5 `data-engineering-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ETL, ELT, lakehouse, dbt.
- You need a repeatable documentation workflow grounded in airflow, dbt, spark.
- The outcome must be judged by freshness, row count drift, pipeline SLA.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for freshness and row count drift.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `airflow`: validate a change
- `dbt`: produce evidence
- `spark`: produce evidence
- `duckdb`: inspect state
- `great expectations`: enforce a guardrail

## Verification checklist

- [ ] `freshness` checked against baseline
- [ ] `row count drift` checked against baseline
- [ ] `pipeline SLA` checked against baseline
- [ ] `storage cost` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `data-engineering-documenter-lead`
- `data-engineering-documenter-senior`
- `data-engineering-documenter-principal`
- `data-engineering-documenter-forensic`
- `data-engineering-documenter-pragmatic`
