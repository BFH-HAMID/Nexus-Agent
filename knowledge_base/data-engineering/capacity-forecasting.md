# Data Engineering: Capacity Forecasting

> Domain `data-engineering` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in data engineering.
Primary signals: freshness, row count drift, pipeline SLA, storage cost.

## Preconditions

- Current state of `ETL` recorded with timestamp and owner.
- Current state of `ELT` recorded with timestamp and owner.
- Current state of `lakehouse` recorded with timestamp and owner.
- Current state of `dbt` recorded with timestamp and owner.
- Current state of `partitioning` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare ETL using `airflow`.
- Capture freshness before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect ELT using `dbt`.
- Capture row count drift before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute lakehouse using `spark`.
- Capture pipeline SLA before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate dbt using `duckdb`.
- Capture storage cost before and after.
- Note any deviation from the expected state.

### 5. Record

- Record partitioning using `great expectations`.
- Capture freshness before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `freshness` improves | change is effective | proceed to next phase |
| `freshness` regresses | hidden coupling in ETL | pause and investigate |
| `freshness` unchanged | airflow did not affect the target | revisit hypothesis |

| `row count drift` improves | change is effective | proceed to next phase |
| `row count drift` regresses | hidden coupling in ELT | pause and investigate |
| `row count drift` unchanged | dbt did not affect the target | revisit hypothesis |

| `pipeline SLA` improves | change is effective | proceed to next phase |
| `pipeline SLA` regresses | hidden coupling in lakehouse | pause and investigate |
| `pipeline SLA` unchanged | spark did not affect the target | revisit hypothesis |

| `storage cost` improves | change is effective | proceed to next phase |
| `storage cost` regresses | hidden coupling in dbt | pause and investigate |
| `storage cost` unchanged | duckdb did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good ETL state.
3. Re-measure freshness and row count drift and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

Data Engineering এ Capacity Forecasting করার আগে ETL, ELT, lakehouse যাচাই করুন এবং freshness, row count drift এর বেসলাইন সংরক্ষণ করুন।
