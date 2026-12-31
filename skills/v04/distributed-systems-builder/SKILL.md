---
name: v04-distributed-systems-builder
description: Implementation procedure for distributed systems (5 speciali
---

# Implementation — Distributed Systems

Applies to the 5 `distributed-systems-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves consensus, sharding, replication, idempotency.
- You need a repeatable implementation workflow grounded in raft, kafka, etcd.
- The outcome must be judged by tail latency, split-brain risk, recovery point.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for tail latency and split-brain risk.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `raft`: produce evidence
- `kafka`: validate a change
- `etcd`: inspect state
- `grpc`: validate a change
- `protobuf`: produce evidence

## Verification checklist

- [ ] `tail latency` checked against baseline
- [ ] `split-brain risk` checked against baseline
- [ ] `recovery point` checked against baseline
- [ ] `throughput` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `distributed-systems-builder-lead`
- `distributed-systems-builder-senior`
- `distributed-systems-builder-principal`
- `distributed-systems-builder-forensic`
- `distributed-systems-builder-pragmatic`
