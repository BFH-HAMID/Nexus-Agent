---
name: v04-backend-architecture-tester
description: Test procedure for backend architecture (5 specialists)
---

# Test — Backend Architecture

Applies to the 5 `backend-architecture-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves domain boundaries, API contracts, transactions, caching.
- You need a repeatable test workflow grounded in fastapi, grpc, redis.
- The outcome must be judged by p99 latency, error rate, connection pool.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for p99 latency and error rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `fastapi`: produce evidence
- `grpc`: validate a change
- `redis`: inspect state
- `postgres`: produce evidence
- `celery`: produce evidence

## Verification checklist

- [ ] `p99 latency` checked against baseline
- [ ] `error rate` checked against baseline
- [ ] `connection pool` checked against baseline
- [ ] `throughput` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `backend-architecture-tester-lead`
- `backend-architecture-tester-senior`
- `backend-architecture-tester-principal`
- `backend-architecture-tester-forensic`
- `backend-architecture-tester-pragmatic`
