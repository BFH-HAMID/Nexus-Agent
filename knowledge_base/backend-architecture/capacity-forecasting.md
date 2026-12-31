# Backend Architecture: Capacity Forecasting

> Domain `backend-architecture` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in backend architecture.
Primary signals: p99 latency, error rate, connection pool, throughput.

## Preconditions

- Current state of `domain boundaries` recorded with timestamp and owner.
- Current state of `API contracts` recorded with timestamp and owner.
- Current state of `transactions` recorded with timestamp and owner.
- Current state of `caching` recorded with timestamp and owner.
- Current state of `rate limiting` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare domain boundaries using `fastapi`.
- Capture p99 latency before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect API contracts using `grpc`.
- Capture error rate before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute transactions using `redis`.
- Capture connection pool before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate caching using `postgres`.
- Capture throughput before and after.
- Note any deviation from the expected state.

### 5. Record

- Record rate limiting using `celery`.
- Capture p99 latency before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `p99 latency` improves | change is effective | proceed to next phase |
| `p99 latency` regresses | hidden coupling in domain boundaries | pause and investigate |
| `p99 latency` unchanged | fastapi did not affect the target | revisit hypothesis |

| `error rate` improves | change is effective | proceed to next phase |
| `error rate` regresses | hidden coupling in API contracts | pause and investigate |
| `error rate` unchanged | grpc did not affect the target | revisit hypothesis |

| `connection pool` improves | change is effective | proceed to next phase |
| `connection pool` regresses | hidden coupling in transactions | pause and investigate |
| `connection pool` unchanged | redis did not affect the target | revisit hypothesis |

| `throughput` improves | change is effective | proceed to next phase |
| `throughput` regresses | hidden coupling in caching | pause and investigate |
| `throughput` unchanged | postgres did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good domain boundaries state.
3. Re-measure p99 latency and error rate and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

Backend Architecture এ Capacity Forecasting করার আগে domain boundaries, API contracts, transactions যাচাই করুন এবং p99 latency, error rate এর বেসলাইন সংরক্ষণ করুন।
