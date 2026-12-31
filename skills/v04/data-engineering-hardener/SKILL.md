---
name: v04-data-engineering-hardener
description: Hardening procedure for data engineering (5 specialists)
---

# Hardening — Data Engineering

Applies to the 5 `data-engineering-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves ETL, ELT, lakehouse, dbt.
- You need a repeatable hardening workflow grounded in airflow, dbt, spark.
- The outcome must be judged by freshness, row count drift, pipeline SLA.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for freshness and row count drift.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `airflow`: validate a change
- `dbt`: produce evidence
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

- `data-engineering-hardener-lead`
- `data-engineering-hardener-senior`
- `data-engineering-hardener-principal`
- `data-engineering-hardener-forensic`
- `data-engineering-hardener-pragmatic`
