---
name: v04-distributed-systems-migrator
description: Migration procedure for distributed systems (5 specialists)
---

# Migration — Distributed Systems

Applies to the 5 `distributed-systems-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves consensus, sharding, replication, idempotency.
- You need a repeatable migration workflow grounded in raft, kafka, etcd.
- The outcome must be judged by tail latency, split-brain risk, recovery point.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for tail latency and split-brain risk.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `raft`: validate a change
- `kafka`: inspect state
- `etcd`: produce evidence
- `grpc`: produce evidence
- `protobuf`: validate a change

## Verification checklist

- [ ] `tail latency` checked against baseline
- [ ] `split-brain risk` checked against baseline
- [ ] `recovery point` checked against baseline
- [ ] `throughput` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `distributed-systems-migrator-lead`
- `distributed-systems-migrator-senior`
- `distributed-systems-migrator-principal`
- `distributed-systems-migrator-forensic`
- `distributed-systems-migrator-pragmatic`
