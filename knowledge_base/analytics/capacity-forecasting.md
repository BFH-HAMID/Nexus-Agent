# Analytics Engineering: Capacity Forecasting

> Domain `analytics` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in analytics engineering.
Primary signals: metric parity, query latency, definition drift, test coverage.

## Preconditions

- Current state of `metrics layer` recorded with timestamp and owner.
- Current state of `semantic models` recorded with timestamp and owner.
- Current state of `cohorts` recorded with timestamp and owner.
- Current state of `funnels` recorded with timestamp and owner.
- Current state of `A/B tests` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare metrics layer using `dbt`.
- Capture metric parity before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect semantic models using `metabase`.
- Capture query latency before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute cohorts using `sql`.
- Capture definition drift before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate funnels using `looker`.
- Capture test coverage before and after.
- Note any deviation from the expected state.

### 5. Record

- Record A/B tests using `python`.
- Capture metric parity before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `metric parity` improves | change is effective | proceed to next phase |
| `metric parity` regresses | hidden coupling in metrics layer | pause and investigate |
| `metric parity` unchanged | dbt did not affect the target | revisit hypothesis |

| `query latency` improves | change is effective | proceed to next phase |
| `query latency` regresses | hidden coupling in semantic models | pause and investigate |
| `query latency` unchanged | metabase did not affect the target | revisit hypothesis |

| `definition drift` improves | change is effective | proceed to next phase |
| `definition drift` regresses | hidden coupling in cohorts | pause and investigate |
| `definition drift` unchanged | sql did not affect the target | revisit hypothesis |

| `test coverage` improves | change is effective | proceed to next phase |
| `test coverage` regresses | hidden coupling in funnels | pause and investigate |
| `test coverage` unchanged | looker did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good metrics layer state.
3. Re-measure metric parity and query latency and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

Analytics Engineering এ Capacity Forecasting করার আগে metrics layer, semantic models, cohorts যাচাই করুন এবং metric parity, query latency এর বেসলাইন সংরক্ষণ করুন।
