---
name: v04-api-design-hardener
description: Hardening procedure for api design (5 specialists)
---

# Hardening — API Design

Applies to the 5 `api-design-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves REST, GraphQL, idempotency keys, pagination.
- You need a repeatable hardening workflow grounded in openapi, grpc, stripe.
- The outcome must be judged by contract stability, breaking changes, p95 latency.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for contract stability and breaking changes.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openapi`: enforce a guardrail
- `grpc`: produce evidence
- `stripe`: produce evidence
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

- `api-design-hardener-lead`
- `api-design-hardener-senior`
- `api-design-hardener-principal`
- `api-design-hardener-forensic`
- `api-design-hardener-pragmatic`
