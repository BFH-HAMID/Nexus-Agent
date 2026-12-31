---
name: v04-api-design-migrator
description: Migration procedure for api design (5 specialists)
---

# Migration — API Design

Applies to the 5 `api-design-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves REST, GraphQL, idempotency keys, pagination.
- You need a repeatable migration workflow grounded in openapi, grpc, stripe.
- The outcome must be judged by contract stability, breaking changes, p95 latency.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for contract stability and breaking changes.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openapi`: produce evidence
- `grpc`: produce evidence
- `stripe`: inspect state
- `postman`: produce evidence
- `schemathesis`: inspect state

## Verification checklist

- [ ] `contract stability` checked against baseline
- [ ] `breaking changes` checked against baseline
- [ ] `p95 latency` checked against baseline
- [ ] `error semantics` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `api-design-migrator-lead`
- `api-design-migrator-senior`
- `api-design-migrator-principal`
- `api-design-migrator-forensic`
- `api-design-migrator-pragmatic`
