---
name: v04-distributed-systems-debugger
description: Diagnostics procedure for distributed systems (5 specialists
---

# Diagnostics — Distributed Systems

Applies to the 5 `distributed-systems-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves consensus, sharding, replication, idempotency.
- You need a repeatable diagnostics workflow grounded in raft, kafka, etcd.
- The outcome must be judged by tail latency, split-brain risk, recovery point.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for tail latency and split-brain risk.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `raft`: enforce a guardrail
- `kafka`: validate a change
- `etcd`: validate a change
- `grpc`: validate a change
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

- `distributed-systems-debugger-lead`
- `distributed-systems-debugger-senior`
- `distributed-systems-debugger-principal`
- `distributed-systems-debugger-forensic`
- `distributed-systems-debugger-pragmatic`
