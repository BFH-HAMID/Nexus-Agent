# Database Engineering: Capacity Forecasting

> Domain `database-engineering` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in database engineering.
Primary signals: slow queries, cache hit ratio, bloat, lock wait.

## Preconditions

- Current state of `query plans` recorded with timestamp and owner.
- Current state of `indexes` recorded with timestamp and owner.
- Current state of `migrations` recorded with timestamp and owner.
- Current state of `MVCC` recorded with timestamp and owner.
- Current state of `locking` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare query plans using `postgres`.
- Capture slow queries before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect indexes using `explain`.
- Capture cache hit ratio before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute migrations using `pgbouncer`.
- Capture bloat before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate MVCC using `flyway`.
- Capture lock wait before and after.
- Note any deviation from the expected state.

### 5. Record

- Record locking using `sqlite`.
- Capture slow queries before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `slow queries` improves | change is effective | proceed to next phase |
| `slow queries` regresses | hidden coupling in query plans | pause and investigate |
| `slow queries` unchanged | postgres did not affect the target | revisit hypothesis |

| `cache hit ratio` improves | change is effective | proceed to next phase |
| `cache hit ratio` regresses | hidden coupling in indexes | pause and investigate |
| `cache hit ratio` unchanged | explain did not affect the target | revisit hypothesis |

| `bloat` improves | change is effective | proceed to next phase |
| `bloat` regresses | hidden coupling in migrations | pause and investigate |
| `bloat` unchanged | pgbouncer did not affect the target | revisit hypothesis |

| `lock wait` improves | change is effective | proceed to next phase |
| `lock wait` regresses | hidden coupling in MVCC | pause and investigate |
| `lock wait` unchanged | flyway did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good query plans state.
3. Re-measure slow queries and cache hit ratio and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

Database Engineering এ Capacity Forecasting করার আগে query plans, indexes, migrations যাচাই করুন এবং slow queries, cache hit ratio এর বেসলাইন সংরক্ষণ করুন।
