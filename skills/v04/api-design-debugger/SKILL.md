---
name: v04-api-design-debugger
description: Diagnostics procedure for api design (5 specialists)
---

# Diagnostics — API Design

Applies to the 5 `api-design-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves REST, GraphQL, idempotency keys, pagination.
- You need a repeatable diagnostics workflow grounded in openapi, grpc, stripe.
- The outcome must be judged by contract stability, breaking changes, p95 latency.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for contract stability and breaking changes.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openapi`: enforce a guardrail
- `grpc`: enforce a guardrail
- `stripe`: produce evidence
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

- `api-design-debugger-lead`
- `api-design-debugger-senior`
- `api-design-debugger-principal`
- `api-design-debugger-forensic`
- `api-design-debugger-pragmatic`
