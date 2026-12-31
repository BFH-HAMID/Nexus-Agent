---
name: v04-distributed-systems-documenter
description: Documentation procedure for distributed systems (5 specialis
---

# Documentation — Distributed Systems

Applies to the 5 `distributed-systems-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves consensus, sharding, replication, idempotency.
- You need a repeatable documentation workflow grounded in raft, kafka, etcd.
- The outcome must be judged by tail latency, split-brain risk, recovery point.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for tail latency and split-brain risk.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `raft`: enforce a guardrail
- `kafka`: inspect state
- `etcd`: validate a change
- `grpc`: validate a change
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

- `distributed-systems-documenter-lead`
- `distributed-systems-documenter-senior`
- `distributed-systems-documenter-principal`
- `distributed-systems-documenter-forensic`
- `distributed-systems-documenter-pragmatic`
