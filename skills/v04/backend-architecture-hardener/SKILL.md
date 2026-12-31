---
name: v04-backend-architecture-hardener
description: Hardening procedure for backend architecture (5 specialists)
---

# Hardening — Backend Architecture

Applies to the 5 `backend-architecture-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves domain boundaries, API contracts, transactions, caching.
- You need a repeatable hardening workflow grounded in fastapi, grpc, redis.
- The outcome must be judged by p99 latency, error rate, connection pool.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for p99 latency and error rate.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `fastapi`: produce evidence
- `grpc`: inspect state
- `redis`: inspect state
- `postgres`: inspect state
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

- `backend-architecture-hardener-lead`
- `backend-architecture-hardener-senior`
- `backend-architecture-hardener-principal`
- `backend-architecture-hardener-forensic`
- `backend-architecture-hardener-pragmatic`
