---
name: v04-api-design-documenter
description: Documentation procedure for api design (5 specialists)
---

# Documentation — API Design

Applies to the 5 `api-design-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves REST, GraphQL, idempotency keys, pagination.
- You need a repeatable documentation workflow grounded in openapi, grpc, stripe.
- The outcome must be judged by contract stability, breaking changes, p95 latency.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for contract stability and breaking changes.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openapi`: validate a change
- `grpc`: validate a change
- `stripe`: produce evidence
- `postman`: produce evidence
- `schemathesis`: produce evidence

## Verification checklist

- [ ] `contract stability` checked against baseline
- [ ] `breaking changes` checked against baseline
- [ ] `p95 latency` checked against baseline
- [ ] `error semantics` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `api-design-documenter-lead`
- `api-design-documenter-senior`
- `api-design-documenter-principal`
- `api-design-documenter-forensic`
- `api-design-documenter-pragmatic`
