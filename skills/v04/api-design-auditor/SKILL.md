---
name: v04-api-design-auditor
description: Compliance procedure for api design (5 specialists)
---

# Compliance — API Design

Applies to the 5 `api-design-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves REST, GraphQL, idempotency keys, pagination.
- You need a repeatable compliance workflow grounded in openapi, grpc, stripe.
- The outcome must be judged by contract stability, breaking changes, p95 latency.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for contract stability and breaking changes.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openapi`: inspect state
- `grpc`: validate a change
- `stripe`: validate a change
- `postman`: inspect state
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

- `api-design-auditor-lead`
- `api-design-auditor-senior`
- `api-design-auditor-principal`
- `api-design-auditor-forensic`
- `api-design-auditor-pragmatic`
