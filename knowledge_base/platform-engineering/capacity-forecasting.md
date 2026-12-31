# Platform Engineering: Capacity Forecasting

> Domain `platform-engineering` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in platform engineering.
Primary signals: lead time, deployment frequency, toil ratio, developer satisfaction.

## Preconditions

- Current state of `internal developer platform` recorded with timestamp and owner.
- Current state of `golden paths` recorded with timestamp and owner.
- Current state of `backstage` recorded with timestamp and owner.
- Current state of `CI templates` recorded with timestamp and owner.
- Current state of `self-service` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare internal developer platform using `backstage`.
- Capture lead time before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect golden paths using `github actions`.
- Capture deployment frequency before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute backstage using `argocd`.
- Capture toil ratio before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate CI templates using `crossplane`.
- Capture developer satisfaction before and after.
- Note any deviation from the expected state.

### 5. Record

- Record self-service using `vault`.
- Capture lead time before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `lead time` improves | change is effective | proceed to next phase |
| `lead time` regresses | hidden coupling in internal developer platform | pause and investigate |
| `lead time` unchanged | backstage did not affect the target | revisit hypothesis |

| `deployment frequency` improves | change is effective | proceed to next phase |
| `deployment frequency` regresses | hidden coupling in golden paths | pause and investigate |
| `deployment frequency` unchanged | github actions did not affect the target | revisit hypothesis |

| `toil ratio` improves | change is effective | proceed to next phase |
| `toil ratio` regresses | hidden coupling in backstage | pause and investigate |
| `toil ratio` unchanged | argocd did not affect the target | revisit hypothesis |

| `developer satisfaction` improves | change is effective | proceed to next phase |
| `developer satisfaction` regresses | hidden coupling in CI templates | pause and investigate |
| `developer satisfaction` unchanged | crossplane did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good internal developer platform state.
3. Re-measure lead time and deployment frequency and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

Platform Engineering এ Capacity Forecasting করার আগে internal developer platform, golden paths, backstage যাচাই করুন এবং lead time, deployment frequency এর বেসলাইন সংরক্ষণ করুন।
