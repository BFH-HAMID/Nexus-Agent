---
name: v04-api-design-automator
description: Automation procedure for api design (5 specialists)
---

# Automation — API Design

Applies to the 5 `api-design-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves REST, GraphQL, idempotency keys, pagination.
- You need a repeatable automation workflow grounded in openapi, grpc, stripe.
- The outcome must be judged by contract stability, breaking changes, p95 latency.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for contract stability and breaking changes.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openapi`: produce evidence
- `grpc`: enforce a guardrail
- `stripe`: produce evidence
- `postman`: validate a change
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

- `api-design-automator-lead`
- `api-design-automator-senior`
- `api-design-automator-principal`
- `api-design-automator-forensic`
- `api-design-automator-pragmatic`
