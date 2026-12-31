---
name: v04-distributed-systems-automator
description: Automation procedure for distributed systems (5 specialists)
---

# Automation — Distributed Systems

Applies to the 5 `distributed-systems-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves consensus, sharding, replication, idempotency.
- You need a repeatable automation workflow grounded in raft, kafka, etcd.
- The outcome must be judged by tail latency, split-brain risk, recovery point.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for tail latency and split-brain risk.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `raft`: validate a change
- `kafka`: inspect state
- `etcd`: enforce a guardrail
- `grpc`: produce evidence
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

- `distributed-systems-automator-lead`
- `distributed-systems-automator-senior`
- `distributed-systems-automator-principal`
- `distributed-systems-automator-forensic`
- `distributed-systems-automator-pragmatic`
