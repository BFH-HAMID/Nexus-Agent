---
name: v04-distributed-systems-hardener
description: Hardening procedure for distributed systems (5 specialists)
---

# Hardening — Distributed Systems

Applies to the 5 `distributed-systems-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves consensus, sharding, replication, idempotency.
- You need a repeatable hardening workflow grounded in raft, kafka, etcd.
- The outcome must be judged by tail latency, split-brain risk, recovery point.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for tail latency and split-brain risk.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `raft`: produce evidence
- `kafka`: enforce a guardrail
- `etcd`: enforce a guardrail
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

- `distributed-systems-hardener-lead`
- `distributed-systems-hardener-senior`
- `distributed-systems-hardener-principal`
- `distributed-systems-hardener-forensic`
- `distributed-systems-hardener-pragmatic`
