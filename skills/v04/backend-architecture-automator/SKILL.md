---
name: v04-backend-architecture-automator
description: Automation procedure for backend architecture (5 specialists
---

# Automation — Backend Architecture

Applies to the 5 `backend-architecture-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves domain boundaries, API contracts, transactions, caching.
- You need a repeatable automation workflow grounded in fastapi, grpc, redis.
- The outcome must be judged by p99 latency, error rate, connection pool.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for p99 latency and error rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `fastapi`: inspect state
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

- `backend-architecture-automator-lead`
- `backend-architecture-automator-senior`
- `backend-architecture-automator-principal`
- `backend-architecture-automator-forensic`
- `backend-architecture-automator-pragmatic`
