---
name: v04-data-engineering-reviewer
description: Review procedure for data engineering (5 specialists)
---

# Review — Data Engineering

Applies to the 5 `data-engineering-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ETL, ELT, lakehouse, dbt.
- You need a repeatable review workflow grounded in airflow, dbt, spark.
- The outcome must be judged by freshness, row count drift, pipeline SLA.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
4. Record the measurement for freshness and row count drift.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `airflow`: inspect state
- `dbt`: produce evidence
- `spark`: enforce a guardrail
- `duckdb`: enforce a guardrail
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

- `data-engineering-reviewer-lead`
- `data-engineering-reviewer-senior`
- `data-engineering-reviewer-principal`
- `data-engineering-reviewer-forensic`
- `data-engineering-reviewer-pragmatic`
