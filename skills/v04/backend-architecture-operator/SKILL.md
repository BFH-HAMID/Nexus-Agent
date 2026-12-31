---
name: v04-backend-architecture-operator
description: Operations procedure for backend architecture (5 specialists
---

# Operations — Backend Architecture

Applies to the 5 `backend-architecture-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves domain boundaries, API contracts, transactions, caching.
- You need a repeatable operations workflow grounded in fastapi, grpc, redis.
- The outcome must be judged by p99 latency, error rate, connection pool.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for p99 latency and error rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `fastapi`: inspect state
- `grpc`: validate a change
- `redis`: validate a change
- `postgres`: validate a change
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

- `backend-architecture-operator-lead`
- `backend-architecture-operator-senior`
- `backend-architecture-operator-principal`
- `backend-architecture-operator-forensic`
- `backend-architecture-operator-pragmatic`
