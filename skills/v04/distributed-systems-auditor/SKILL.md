---
name: v04-distributed-systems-auditor
description: Compliance procedure for distributed systems (5 specialists)
---

# Compliance — Distributed Systems

Applies to the 5 `distributed-systems-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves consensus, sharding, replication, idempotency.
- You need a repeatable compliance workflow grounded in raft, kafka, etcd.
- The outcome must be judged by tail latency, split-brain risk, recovery point.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for tail latency and split-brain risk.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `raft`: produce evidence
- `kafka`: inspect state
- `etcd`: enforce a guardrail
- `grpc`: inspect state
- `protobuf`: enforce a guardrail

## Verification checklist

- [ ] `tail latency` checked against baseline
- [ ] `split-brain risk` checked against baseline
- [ ] `recovery point` checked against baseline
- [ ] `throughput` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `distributed-systems-auditor-lead`
- `distributed-systems-auditor-senior`
- `distributed-systems-auditor-principal`
- `distributed-systems-auditor-forensic`
- `distributed-systems-auditor-pragmatic`
