# Performance Engineering: Capacity Forecasting

> Domain `performance` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in performance engineering.
Primary signals: p99 latency, CPU per request, memory peak, GC pauses.

## Preconditions

- Current state of `profiling` recorded with timestamp and owner.
- Current state of `flame graphs` recorded with timestamp and owner.
- Current state of `allocation` recorded with timestamp and owner.
- Current state of `benchmarks` recorded with timestamp and owner.
- Current state of `caching` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare profiling using `py-spy`.
- Capture p99 latency before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect flame graphs using `perf`.
- Capture CPU per request before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute allocation using `locust`.
- Capture memory peak before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate benchmarks using `k6`.
- Capture GC pauses before and after.
- Note any deviation from the expected state.

### 5. Record

- Record caching using `cProfile`.
- Capture p99 latency before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `p99 latency` improves | change is effective | proceed to next phase |
| `p99 latency` regresses | hidden coupling in profiling | pause and investigate |
| `p99 latency` unchanged | py-spy did not affect the target | revisit hypothesis |

| `CPU per request` improves | change is effective | proceed to next phase |
| `CPU per request` regresses | hidden coupling in flame graphs | pause and investigate |
| `CPU per request` unchanged | perf did not affect the target | revisit hypothesis |

| `memory peak` improves | change is effective | proceed to next phase |
| `memory peak` regresses | hidden coupling in allocation | pause and investigate |
| `memory peak` unchanged | locust did not affect the target | revisit hypothesis |

| `GC pauses` improves | change is effective | proceed to next phase |
| `GC pauses` regresses | hidden coupling in benchmarks | pause and investigate |
| `GC pauses` unchanged | k6 did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good profiling state.
3. Re-measure p99 latency and CPU per request and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

Performance Engineering এ Capacity Forecasting করার আগে profiling, flame graphs, allocation যাচাই করুন এবং p99 latency, CPU per request এর বেসলাইন সংরক্ষণ করুন।
