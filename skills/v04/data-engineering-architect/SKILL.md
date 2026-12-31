---
name: v04-data-engineering-architect
description: Architecture procedure for data engineering (5 specialists)
---

# Architecture — Data Engineering

Applies to the 5 `data-engineering-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ETL, ELT, lakehouse, dbt.
- You need a repeatable architecture workflow grounded in airflow, dbt, spark.
- The outcome must be judged by freshness, row count drift, pipeline SLA.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for freshness and row count drift.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `airflow`: inspect state
- `dbt`: inspect state
- `spark`: enforce a guardrail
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

- `data-engineering-architect-lead`
- `data-engineering-architect-senior`
- `data-engineering-architect-principal`
- `data-engineering-architect-forensic`
- `data-engineering-architect-pragmatic`
