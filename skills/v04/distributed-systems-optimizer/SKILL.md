---
name: v04-distributed-systems-optimizer
description: Performance procedure for distributed systems (5 specialists
---

# Performance — Distributed Systems

Applies to the 5 `distributed-systems-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves consensus, sharding, replication, idempotency.
- You need a repeatable performance workflow grounded in raft, kafka, etcd.
- The outcome must be judged by tail latency, split-brain risk, recovery point.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for tail latency and split-brain risk.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `raft`: enforce a guardrail
- `kafka`: validate a change
- `etcd`: inspect state
- `grpc`: inspect state
- `protobuf`: inspect state

## Verification checklist

- [ ] `tail latency` checked against baseline
- [ ] `split-brain risk` checked against baseline
- [ ] `recovery point` checked against baseline
- [ ] `throughput` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `distributed-systems-optimizer-lead`
- `distributed-systems-optimizer-senior`
- `distributed-systems-optimizer-principal`
- `distributed-systems-optimizer-forensic`
- `distributed-systems-optimizer-pragmatic`
