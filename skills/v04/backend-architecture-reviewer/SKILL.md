---
name: v04-backend-architecture-reviewer
description: Review procedure for backend architecture (5 specialists)
---

# Review — Backend Architecture

Applies to the 5 `backend-architecture-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves domain boundaries, API contracts, transactions, caching.
- You need a repeatable review workflow grounded in fastapi, grpc, redis.
- The outcome must be judged by p99 latency, error rate, connection pool.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
4. Record the measurement for p99 latency and error rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `fastapi`: produce evidence
- `grpc`: produce evidence
- `redis`: inspect state
- `postgres`: enforce a guardrail
- `celery`: inspect state

## Verification checklist

- [ ] `p99 latency` checked against baseline
- [ ] `error rate` checked against baseline
- [ ] `connection pool` checked against baseline
- [ ] `throughput` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `backend-architecture-reviewer-lead`
- `backend-architecture-reviewer-senior`
- `backend-architecture-reviewer-principal`
- `backend-architecture-reviewer-forensic`
- `backend-architecture-reviewer-pragmatic`
