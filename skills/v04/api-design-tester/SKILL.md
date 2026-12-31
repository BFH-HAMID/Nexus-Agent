---
name: v04-api-design-tester
description: Test procedure for api design (5 specialists)
---

# Test — API Design

Applies to the 5 `api-design-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves REST, GraphQL, idempotency keys, pagination.
- You need a repeatable test workflow grounded in openapi, grpc, stripe.
- The outcome must be judged by contract stability, breaking changes, p95 latency.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for contract stability and breaking changes.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openapi`: validate a change
- `grpc`: validate a change
- `stripe`: inspect state
- `postman`: validate a change
- `schemathesis`: enforce a guardrail

## Verification checklist

- [ ] `contract stability` checked against baseline
- [ ] `breaking changes` checked against baseline
- [ ] `p95 latency` checked against baseline
- [ ] `error semantics` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `api-design-tester-lead`
- `api-design-tester-senior`
- `api-design-tester-principal`
- `api-design-tester-forensic`
- `api-design-tester-pragmatic`
