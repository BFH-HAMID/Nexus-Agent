---
name: v04-distributed-systems-operator
description: Operations procedure for distributed systems (5 specialists)
---

# Operations — Distributed Systems

Applies to the 5 `distributed-systems-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves consensus, sharding, replication, idempotency.
- You need a repeatable operations workflow grounded in raft, kafka, etcd.
- The outcome must be judged by tail latency, split-brain risk, recovery point.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for tail latency and split-brain risk.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `raft`: enforce a guardrail
- `kafka`: inspect state
- `etcd`: enforce a guardrail
- `grpc`: inspect state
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

- `distributed-systems-operator-lead`
- `distributed-systems-operator-senior`
- `distributed-systems-operator-principal`
- `distributed-systems-operator-forensic`
- `distributed-systems-operator-pragmatic`
