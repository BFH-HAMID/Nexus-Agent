---
name: v04-api-design-optimizer
description: Performance procedure for api design (5 specialists)
---

# Performance — API Design

Applies to the 5 `api-design-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves REST, GraphQL, idempotency keys, pagination.
- You need a repeatable performance workflow grounded in openapi, grpc, stripe.
- The outcome must be judged by contract stability, breaking changes, p95 latency.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for contract stability and breaking changes.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openapi`: inspect state
- `grpc`: produce evidence
- `stripe`: inspect state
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

- `api-design-optimizer-lead`
- `api-design-optimizer-senior`
- `api-design-optimizer-principal`
- `api-design-optimizer-forensic`
- `api-design-optimizer-pragmatic`
