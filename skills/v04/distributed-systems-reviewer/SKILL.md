---
name: v04-distributed-systems-reviewer
description: Review procedure for distributed systems (5 specialists)
---

# Review — Distributed Systems

Applies to the 5 `distributed-systems-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves consensus, sharding, replication, idempotency.
- You need a repeatable review workflow grounded in raft, kafka, etcd.
- The outcome must be judged by tail latency, split-brain risk, recovery point.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
4. Record the measurement for tail latency and split-brain risk.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `raft`: produce evidence
- `kafka`: enforce a guardrail
- `etcd`: enforce a guardrail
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

- `distributed-systems-reviewer-lead`
- `distributed-systems-reviewer-senior`
- `distributed-systems-reviewer-principal`
- `distributed-systems-reviewer-forensic`
- `distributed-systems-reviewer-pragmatic`
