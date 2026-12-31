# API Design: Capacity Forecasting

> Domain `api-design` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in api design.
Primary signals: contract stability, breaking changes, p95 latency, error semantics.

## Preconditions

- Current state of `REST` recorded with timestamp and owner.
- Current state of `GraphQL` recorded with timestamp and owner.
- Current state of `idempotency keys` recorded with timestamp and owner.
- Current state of `pagination` recorded with timestamp and owner.
- Current state of `versioning` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare REST using `openapi`.
- Capture contract stability before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect GraphQL using `grpc`.
- Capture breaking changes before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute idempotency keys using `stripe`.
- Capture p95 latency before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate pagination using `postman`.
- Capture error semantics before and after.
- Note any deviation from the expected state.

### 5. Record

- Record versioning using `schemathesis`.
- Capture contract stability before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `contract stability` improves | change is effective | proceed to next phase |
| `contract stability` regresses | hidden coupling in REST | pause and investigate |
| `contract stability` unchanged | openapi did not affect the target | revisit hypothesis |

| `breaking changes` improves | change is effective | proceed to next phase |
| `breaking changes` regresses | hidden coupling in GraphQL | pause and investigate |
| `breaking changes` unchanged | grpc did not affect the target | revisit hypothesis |

| `p95 latency` improves | change is effective | proceed to next phase |
| `p95 latency` regresses | hidden coupling in idempotency keys | pause and investigate |
| `p95 latency` unchanged | stripe did not affect the target | revisit hypothesis |

| `error semantics` improves | change is effective | proceed to next phase |
| `error semantics` regresses | hidden coupling in pagination | pause and investigate |
| `error semantics` unchanged | postman did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good REST state.
3. Re-measure contract stability and breaking changes and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

API Design এ Capacity Forecasting করার আগে REST, GraphQL, idempotency keys যাচাই করুন এবং contract stability, breaking changes এর বেসলাইন সংরক্ষণ করুন।
