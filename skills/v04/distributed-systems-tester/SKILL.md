---
name: v04-distributed-systems-tester
description: Test procedure for distributed systems (5 specialists)
---

# Test — Distributed Systems

Applies to the 5 `distributed-systems-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves consensus, sharding, replication, idempotency.
- You need a repeatable test workflow grounded in raft, kafka, etcd.
- The outcome must be judged by tail latency, split-brain risk, recovery point.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for tail latency and split-brain risk.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `raft`: enforce a guardrail
- `kafka`: produce evidence
- `etcd`: produce evidence
- `grpc`: enforce a guardrail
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

- `distributed-systems-tester-lead`
- `distributed-systems-tester-senior`
- `distributed-systems-tester-principal`
- `distributed-systems-tester-forensic`
- `distributed-systems-tester-pragmatic`
