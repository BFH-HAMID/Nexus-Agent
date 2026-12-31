# Site Reliability: Capacity Forecasting

> Domain `reliability` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in site reliability.
Primary signals: availability, toil hours, burn rate, change failure rate.

## Preconditions

- Current state of `error budgets` recorded with timestamp and owner.
- Current state of `runbooks` recorded with timestamp and owner.
- Current state of `chaos engineering` recorded with timestamp and owner.
- Current state of `capacity planning` recorded with timestamp and owner.
- Current state of `incident response` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare error budgets using `pagerduty`.
- Capture availability before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect runbooks using `chaos mesh`.
- Capture toil hours before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute chaos engineering using `prometheus`.
- Capture burn rate before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate capacity planning using `kubectl`.
- Capture change failure rate before and after.
- Note any deviation from the expected state.

### 5. Record

- Record incident response using `terraform`.
- Capture availability before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `availability` improves | change is effective | proceed to next phase |
| `availability` regresses | hidden coupling in error budgets | pause and investigate |
| `availability` unchanged | pagerduty did not affect the target | revisit hypothesis |

| `toil hours` improves | change is effective | proceed to next phase |
| `toil hours` regresses | hidden coupling in runbooks | pause and investigate |
| `toil hours` unchanged | chaos mesh did not affect the target | revisit hypothesis |

| `burn rate` improves | change is effective | proceed to next phase |
| `burn rate` regresses | hidden coupling in chaos engineering | pause and investigate |
| `burn rate` unchanged | prometheus did not affect the target | revisit hypothesis |

| `change failure rate` improves | change is effective | proceed to next phase |
| `change failure rate` regresses | hidden coupling in capacity planning | pause and investigate |
| `change failure rate` unchanged | kubectl did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good error budgets state.
3. Re-measure availability and toil hours and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

Site Reliability এ Capacity Forecasting করার আগে error budgets, runbooks, chaos engineering যাচাই করুন এবং availability, toil hours এর বেসলাইন সংরক্ষণ করুন।
