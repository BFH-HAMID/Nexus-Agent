---
name: v04-backend-architecture-debugger
description: Diagnostics procedure for backend architecture (5 specialist
---

# Diagnostics — Backend Architecture

Applies to the 5 `backend-architecture-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves domain boundaries, API contracts, transactions, caching.
- You need a repeatable diagnostics workflow grounded in fastapi, grpc, redis.
- The outcome must be judged by p99 latency, error rate, connection pool.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for p99 latency and error rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `fastapi`: validate a change
- `grpc`: produce evidence
- `redis`: produce evidence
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

- `backend-architecture-debugger-lead`
- `backend-architecture-debugger-senior`
- `backend-architecture-debugger-principal`
- `backend-architecture-debugger-forensic`
- `backend-architecture-debugger-pragmatic`
