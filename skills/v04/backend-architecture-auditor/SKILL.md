---
name: v04-backend-architecture-auditor
description: Compliance procedure for backend architecture (5 specialists
---

# Compliance — Backend Architecture

Applies to the 5 `backend-architecture-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves domain boundaries, API contracts, transactions, caching.
- You need a repeatable compliance workflow grounded in fastapi, grpc, redis.
- The outcome must be judged by p99 latency, error rate, connection pool.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for p99 latency and error rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `fastapi`: produce evidence
- `grpc`: validate a change
- `redis`: validate a change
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

- `backend-architecture-auditor-lead`
- `backend-architecture-auditor-senior`
- `backend-architecture-auditor-principal`
- `backend-architecture-auditor-forensic`
- `backend-architecture-auditor-pragmatic`
