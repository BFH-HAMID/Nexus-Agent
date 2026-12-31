# ML Systems: Capacity Forecasting

> Domain `ml-systems` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in ml systems.
Primary signals: AUC, latency p99, drift score, GPU utilization.

## Preconditions

- Current state of `feature stores` recorded with timestamp and owner.
- Current state of `model registry` recorded with timestamp and owner.
- Current state of `drift` recorded with timestamp and owner.
- Current state of `inference serving` recorded with timestamp and owner.
- Current state of `training pipelines` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare feature stores using `mlflow`.
- Capture AUC before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect model registry using `feast`.
- Capture latency p99 before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute drift using `ray`.
- Capture drift score before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate inference serving using `onnx`.
- Capture GPU utilization before and after.
- Note any deviation from the expected state.

### 5. Record

- Record training pipelines using `triton`.
- Capture AUC before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `AUC` improves | change is effective | proceed to next phase |
| `AUC` regresses | hidden coupling in feature stores | pause and investigate |
| `AUC` unchanged | mlflow did not affect the target | revisit hypothesis |

| `latency p99` improves | change is effective | proceed to next phase |
| `latency p99` regresses | hidden coupling in model registry | pause and investigate |
| `latency p99` unchanged | feast did not affect the target | revisit hypothesis |

| `drift score` improves | change is effective | proceed to next phase |
| `drift score` regresses | hidden coupling in drift | pause and investigate |
| `drift score` unchanged | ray did not affect the target | revisit hypothesis |

| `GPU utilization` improves | change is effective | proceed to next phase |
| `GPU utilization` regresses | hidden coupling in inference serving | pause and investigate |
| `GPU utilization` unchanged | onnx did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good feature stores state.
3. Re-measure AUC and latency p99 and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

ML Systems এ Capacity Forecasting করার আগে feature stores, model registry, drift যাচাই করুন এবং AUC, latency p99 এর বেসলাইন সংরক্ষণ করুন।
