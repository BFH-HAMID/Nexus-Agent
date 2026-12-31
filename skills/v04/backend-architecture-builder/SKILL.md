---
name: v04-backend-architecture-builder
description: Implementation procedure for backend architecture (5 special
---

# Implementation — Backend Architecture

Applies to the 5 `backend-architecture-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves domain boundaries, API contracts, transactions, caching.
- You need a repeatable implementation workflow grounded in fastapi, grpc, redis.
- The outcome must be judged by p99 latency, error rate, connection pool.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for p99 latency and error rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `fastapi`: validate a change
- `grpc`: validate a change
- `redis`: validate a change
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

- `backend-architecture-builder-lead`
- `backend-architecture-builder-senior`
- `backend-architecture-builder-principal`
- `backend-architecture-builder-forensic`
- `backend-architecture-builder-pragmatic`
