---
name: v04-api-design-builder
description: Implementation procedure for api design (5 specialists)
---

# Implementation — API Design

Applies to the 5 `api-design-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves REST, GraphQL, idempotency keys, pagination.
- You need a repeatable implementation workflow grounded in openapi, grpc, stripe.
- The outcome must be judged by contract stability, breaking changes, p95 latency.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for contract stability and breaking changes.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openapi`: enforce a guardrail
- `grpc`: validate a change
- `stripe`: enforce a guardrail
- `postman`: enforce a guardrail
- `schemathesis`: validate a change

## Verification checklist

- [ ] `contract stability` checked against baseline
- [ ] `breaking changes` checked against baseline
- [ ] `p95 latency` checked against baseline
- [ ] `error semantics` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `api-design-builder-lead`
- `api-design-builder-senior`
- `api-design-builder-principal`
- `api-design-builder-forensic`
- `api-design-builder-pragmatic`
