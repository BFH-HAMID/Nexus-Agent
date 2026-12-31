---
name: v04-data-engineering-tester
description: Test procedure for data engineering (5 specialists)
---

# Test — Data Engineering

Applies to the 5 `data-engineering-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ETL, ELT, lakehouse, dbt.
- You need a repeatable test workflow grounded in airflow, dbt, spark.
- The outcome must be judged by freshness, row count drift, pipeline SLA.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for freshness and row count drift.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `airflow`: validate a change
- `dbt`: enforce a guardrail
- `spark`: inspect state
- `duckdb`: produce evidence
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

- `data-engineering-tester-lead`
- `data-engineering-tester-senior`
- `data-engineering-tester-principal`
- `data-engineering-tester-forensic`
- `data-engineering-tester-pragmatic`
