---
name: v04-distributed-systems-architect
description: Architecture procedure for distributed systems (5 specialist
---

# Architecture — Distributed Systems

Applies to the 5 `distributed-systems-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves consensus, sharding, replication, idempotency.
- You need a repeatable architecture workflow grounded in raft, kafka, etcd.
- The outcome must be judged by tail latency, split-brain risk, recovery point.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for tail latency and split-brain risk.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `raft`: enforce a guardrail
- `kafka`: produce evidence
- `etcd`: produce evidence
- `grpc`: enforce a guardrail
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

- `distributed-systems-architect-lead`
- `distributed-systems-architect-senior`
- `distributed-systems-architect-principal`
- `distributed-systems-architect-forensic`
- `distributed-systems-architect-pragmatic`
