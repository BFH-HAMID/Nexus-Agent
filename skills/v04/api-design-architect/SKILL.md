---
name: v04-api-design-architect
description: Architecture procedure for api design (5 specialists)
---

# Architecture — API Design

Applies to the 5 `api-design-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves REST, GraphQL, idempotency keys, pagination.
- You need a repeatable architecture workflow grounded in openapi, grpc, stripe.
- The outcome must be judged by contract stability, breaking changes, p95 latency.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for contract stability and breaking changes.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openapi`: enforce a guardrail
- `grpc`: produce evidence
- `stripe`: produce evidence
- `postman`: inspect state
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

- `api-design-architect-lead`
- `api-design-architect-senior`
- `api-design-architect-principal`
- `api-design-architect-forensic`
- `api-design-architect-pragmatic`
