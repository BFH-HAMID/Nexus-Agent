---
name: v04-api-design-operator
description: Operations procedure for api design (5 specialists)
---

# Operations — API Design

Applies to the 5 `api-design-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves REST, GraphQL, idempotency keys, pagination.
- You need a repeatable operations workflow grounded in openapi, grpc, stripe.
- The outcome must be judged by contract stability, breaking changes, p95 latency.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for contract stability and breaking changes.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openapi`: enforce a guardrail
- `grpc`: inspect state
- `stripe`: enforce a guardrail
- `postman`: validate a change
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

- `api-design-operator-lead`
- `api-design-operator-senior`
- `api-design-operator-principal`
- `api-design-operator-forensic`
- `api-design-operator-pragmatic`
