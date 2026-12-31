---
name: v04-backend-architecture-migrator
description: Migration procedure for backend architecture (5 specialists)
---

# Migration — Backend Architecture

Applies to the 5 `backend-architecture-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves domain boundaries, API contracts, transactions, caching.
- You need a repeatable migration workflow grounded in fastapi, grpc, redis.
- The outcome must be judged by p99 latency, error rate, connection pool.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for p99 latency and error rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `fastapi`: enforce a guardrail
- `grpc`: produce evidence
- `redis`: validate a change
- `postgres`: enforce a guardrail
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

- `backend-architecture-migrator-lead`
- `backend-architecture-migrator-senior`
- `backend-architecture-migrator-principal`
- `backend-architecture-migrator-forensic`
- `backend-architecture-migrator-pragmatic`
