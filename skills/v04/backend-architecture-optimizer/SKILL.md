---
name: v04-backend-architecture-optimizer
description: Performance procedure for backend architecture (5 specialist
---

# Performance — Backend Architecture

Applies to the 5 `backend-architecture-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves domain boundaries, API contracts, transactions, caching.
- You need a repeatable performance workflow grounded in fastapi, grpc, redis.
- The outcome must be judged by p99 latency, error rate, connection pool.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for p99 latency and error rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `fastapi`: inspect state
- `grpc`: validate a change
- `redis`: produce evidence
- `postgres`: enforce a guardrail
- `celery`: enforce a guardrail

## Verification checklist

- [ ] `p99 latency` checked against baseline
- [ ] `error rate` checked against baseline
- [ ] `connection pool` checked against baseline
- [ ] `throughput` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `backend-architecture-optimizer-lead`
- `backend-architecture-optimizer-senior`
- `backend-architecture-optimizer-principal`
- `backend-architecture-optimizer-forensic`
- `backend-architecture-optimizer-pragmatic`
