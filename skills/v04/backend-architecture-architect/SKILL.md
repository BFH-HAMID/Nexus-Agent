---
name: v04-backend-architecture-architect
description: Architecture procedure for backend architecture (5 specialis
---

# Architecture — Backend Architecture

Applies to the 5 `backend-architecture-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves domain boundaries, API contracts, transactions, caching.
- You need a repeatable architecture workflow grounded in fastapi, grpc, redis.
- The outcome must be judged by p99 latency, error rate, connection pool.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for p99 latency and error rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `fastapi`: enforce a guardrail
- `grpc`: inspect state
- `redis`: inspect state
- `postgres`: produce evidence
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

- `backend-architecture-architect-lead`
- `backend-architecture-architect-senior`
- `backend-architecture-architect-principal`
- `backend-architecture-architect-forensic`
- `backend-architecture-architect-pragmatic`
