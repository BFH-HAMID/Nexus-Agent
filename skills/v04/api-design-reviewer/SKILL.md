---
name: v04-api-design-reviewer
description: Review procedure for api design (5 specialists)
---

# Review — API Design

Applies to the 5 `api-design-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves REST, GraphQL, idempotency keys, pagination.
- You need a repeatable review workflow grounded in openapi, grpc, stripe.
- The outcome must be judged by contract stability, breaking changes, p95 latency.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
4. Record the measurement for contract stability and breaking changes.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openapi`: validate a change
- `grpc`: produce evidence
- `stripe`: enforce a guardrail
- `postman`: produce evidence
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

- `api-design-reviewer-lead`
- `api-design-reviewer-senior`
- `api-design-reviewer-principal`
- `api-design-reviewer-forensic`
- `api-design-reviewer-pragmatic`
