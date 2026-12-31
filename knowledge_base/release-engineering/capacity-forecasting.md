# Release Engineering: Capacity Forecasting

> Domain `release-engineering` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in release engineering.
Primary signals: lead time, rollback time, change failure rate, flag debt.

## Preconditions

- Current state of `release trains` recorded with timestamp and owner.
- Current state of `canary` recorded with timestamp and owner.
- Current state of `blue-green` recorded with timestamp and owner.
- Current state of `feature flags` recorded with timestamp and owner.
- Current state of `rollback` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare release trains using `argocd`.
- Capture lead time before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect canary using `spinnaker`.
- Capture rollback time before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute blue-green using `github actions`.
- Capture change failure rate before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate feature flags using `flipt`.
- Capture flag debt before and after.
- Note any deviation from the expected state.

### 5. Record

- Record rollback using `semver`.
- Capture lead time before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `lead time` improves | change is effective | proceed to next phase |
| `lead time` regresses | hidden coupling in release trains | pause and investigate |
| `lead time` unchanged | argocd did not affect the target | revisit hypothesis |

| `rollback time` improves | change is effective | proceed to next phase |
| `rollback time` regresses | hidden coupling in canary | pause and investigate |
| `rollback time` unchanged | spinnaker did not affect the target | revisit hypothesis |

| `change failure rate` improves | change is effective | proceed to next phase |
| `change failure rate` regresses | hidden coupling in blue-green | pause and investigate |
| `change failure rate` unchanged | github actions did not affect the target | revisit hypothesis |

| `flag debt` improves | change is effective | proceed to next phase |
| `flag debt` regresses | hidden coupling in feature flags | pause and investigate |
| `flag debt` unchanged | flipt did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good release trains state.
3. Re-measure lead time and rollback time and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

Release Engineering এ Capacity Forecasting করার আগে release trains, canary, blue-green যাচাই করুন এবং lead time, rollback time এর বেসলাইন সংরক্ষণ করুন।
