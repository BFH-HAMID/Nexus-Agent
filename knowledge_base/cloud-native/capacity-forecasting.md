# Cloud Native: Capacity Forecasting

> Domain `cloud-native` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in cloud native.
Primary signals: p99 latency, pod restarts, cost per namespace, SLO burn rate.

## Preconditions

- Current state of `kubernetes` recorded with timestamp and owner.
- Current state of `helm` recorded with timestamp and owner.
- Current state of `service mesh` recorded with timestamp and owner.
- Current state of `istio` recorded with timestamp and owner.
- Current state of `istio` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare kubernetes using `kubectl`.
- Capture p99 latency before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect helm using `helm`.
- Capture pod restarts before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute service mesh using `terraform`.
- Capture cost per namespace before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate istio using `kustomize`.
- Capture SLO burn rate before and after.
- Note any deviation from the expected state.

### 5. Record

- Record istio using `argo`.
- Capture p99 latency before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `p99 latency` improves | change is effective | proceed to next phase |
| `p99 latency` regresses | hidden coupling in kubernetes | pause and investigate |
| `p99 latency` unchanged | kubectl did not affect the target | revisit hypothesis |

| `pod restarts` improves | change is effective | proceed to next phase |
| `pod restarts` regresses | hidden coupling in helm | pause and investigate |
| `pod restarts` unchanged | helm did not affect the target | revisit hypothesis |

| `cost per namespace` improves | change is effective | proceed to next phase |
| `cost per namespace` regresses | hidden coupling in service mesh | pause and investigate |
| `cost per namespace` unchanged | terraform did not affect the target | revisit hypothesis |

| `SLO burn rate` improves | change is effective | proceed to next phase |
| `SLO burn rate` regresses | hidden coupling in istio | pause and investigate |
| `SLO burn rate` unchanged | kustomize did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good kubernetes state.
3. Re-measure p99 latency and pod restarts and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

Cloud Native এ Capacity Forecasting করার আগে kubernetes, helm, service mesh যাচাই করুন এবং p99 latency, pod restarts এর বেসলাইন সংরক্ষণ করুন।
