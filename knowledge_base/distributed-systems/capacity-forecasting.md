# Distributed Systems: Capacity Forecasting

> Domain `distributed-systems` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in distributed systems.
Primary signals: tail latency, split-brain risk, recovery point, throughput.

## Preconditions

- Current state of `consensus` recorded with timestamp and owner.
- Current state of `sharding` recorded with timestamp and owner.
- Current state of `replication` recorded with timestamp and owner.
- Current state of `idempotency` recorded with timestamp and owner.
- Current state of `eventual consistency` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare consensus using `raft`.
- Capture tail latency before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect sharding using `kafka`.
- Capture split-brain risk before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute replication using `etcd`.
- Capture recovery point before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate idempotency using `grpc`.
- Capture throughput before and after.
- Note any deviation from the expected state.

### 5. Record

- Record eventual consistency using `protobuf`.
- Capture tail latency before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `tail latency` improves | change is effective | proceed to next phase |
| `tail latency` regresses | hidden coupling in consensus | pause and investigate |
| `tail latency` unchanged | raft did not affect the target | revisit hypothesis |

| `split-brain risk` improves | change is effective | proceed to next phase |
| `split-brain risk` regresses | hidden coupling in sharding | pause and investigate |
| `split-brain risk` unchanged | kafka did not affect the target | revisit hypothesis |

| `recovery point` improves | change is effective | proceed to next phase |
| `recovery point` regresses | hidden coupling in replication | pause and investigate |
| `recovery point` unchanged | etcd did not affect the target | revisit hypothesis |

| `throughput` improves | change is effective | proceed to next phase |
| `throughput` regresses | hidden coupling in idempotency | pause and investigate |
| `throughput` unchanged | grpc did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good consensus state.
3. Re-measure tail latency and split-brain risk and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

Distributed Systems এ Capacity Forecasting করার আগে consensus, sharding, replication যাচাই করুন এবং tail latency, split-brain risk এর বেসলাইন সংরক্ষণ করুন।
