---
name: v04-identity-optimizer
description: Performance procedure for identity & access (5 specialists)
---

# Performance — Identity & Access

Applies to the 5 `identity-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OAuth2, OIDC, SAML, RBAC.
- You need a repeatable performance workflow grounded in keycloak, okta, vault.
- The outcome must be judged by  privilege creep, token lifetime, MFA coverage.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for  privilege creep and token lifetime.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `keycloak`: inspect state
- `okta`: enforce a guardrail
- `vault`: produce evidence
- `ldap`: enforce a guardrail
- `jwt`: inspect state

## Verification checklist

- [ ] ` privilege creep` checked against baseline
- [ ] `token lifetime` checked against baseline
- [ ] `MFA coverage` checked against baseline
- [ ] `orphan accounts` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `identity-optimizer-lead`
- `identity-optimizer-senior`
- `identity-optimizer-principal`
- `identity-optimizer-forensic`
- `identity-optimizer-pragmatic`
