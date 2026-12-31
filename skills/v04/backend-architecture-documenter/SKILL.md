---
name: v04-backend-architecture-documenter
description: Documentation procedure for backend architecture (5 speciali
---

# Documentation — Backend Architecture

Applies to the 5 `backend-architecture-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves domain boundaries, API contracts, transactions, caching.
- You need a repeatable documentation workflow grounded in fastapi, grpc, redis.
- The outcome must be judged by p99 latency, error rate, connection pool.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for p99 latency and error rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `fastapi`: validate a change
- `grpc`: produce evidence
- `redis`: produce evidence
- `postgres`: produce evidence
- `celery`: validate a change

## Verification checklist

- [ ] `p99 latency` checked against baseline
- [ ] `error rate` checked against baseline
- [ ] `connection pool` checked against baseline
- [ ] `throughput` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `backend-architecture-documenter-lead`
- `backend-architecture-documenter-senior`
- `backend-architecture-documenter-principal`
- `backend-architecture-documenter-forensic`
- `backend-architecture-documenter-pragmatic`
