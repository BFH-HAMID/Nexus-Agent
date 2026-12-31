# Observability Engineering: Capacity Forecasting

> Domain `observability` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in observability engineering.
Primary signals: MTTD, MTTR, cardinality, alert precision.

## Preconditions

- Current state of `traces` recorded with timestamp and owner.
- Current state of `metrics` recorded with timestamp and owner.
- Current state of `structured logs` recorded with timestamp and owner.
- Current state of `SLOs` recorded with timestamp and owner.
- Current state of `error budgets` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare traces using `opentelemetry`.
- Capture MTTD before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect metrics using `prometheus`.
- Capture MTTR before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute structured logs using `grafana`.
- Capture cardinality before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate SLOs using `loki`.
- Capture alert precision before and after.
- Note any deviation from the expected state.

### 5. Record

- Record error budgets using `jaeger`.
- Capture MTTD before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `MTTD` improves | change is effective | proceed to next phase |
| `MTTD` regresses | hidden coupling in traces | pause and investigate |
| `MTTD` unchanged | opentelemetry did not affect the target | revisit hypothesis |

| `MTTR` improves | change is effective | proceed to next phase |
| `MTTR` regresses | hidden coupling in metrics | pause and investigate |
| `MTTR` unchanged | prometheus did not affect the target | revisit hypothesis |

| `cardinality` improves | change is effective | proceed to next phase |
| `cardinality` regresses | hidden coupling in structured logs | pause and investigate |
| `cardinality` unchanged | grafana did not affect the target | revisit hypothesis |

| `alert precision` improves | change is effective | proceed to next phase |
| `alert precision` regresses | hidden coupling in SLOs | pause and investigate |
| `alert precision` unchanged | loki did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good traces state.
3. Re-measure MTTD and MTTR and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

Observability Engineering এ Capacity Forecasting করার আগে traces, metrics, structured logs যাচাই করুন এবং MTTD, MTTR এর বেসলাইন সংরক্ষণ করুন।
