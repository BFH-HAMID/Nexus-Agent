---
name: v04-identity-builder
description: Implementation procedure for identity & access (5 specialist
---

# Implementation — Identity & Access

Applies to the 5 `identity-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OAuth2, OIDC, SAML, RBAC.
- You need a repeatable implementation workflow grounded in keycloak, okta, vault.
- The outcome must be judged by  privilege creep, token lifetime, MFA coverage.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for  privilege creep and token lifetime.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `keycloak`: enforce a guardrail
- `okta`: validate a change
- `vault`: enforce a guardrail
- `ldap`: inspect state
- `jwt`: produce evidence

## Verification checklist

- [ ] ` privilege creep` checked against baseline
- [ ] `token lifetime` checked against baseline
- [ ] `MFA coverage` checked against baseline
- [ ] `orphan accounts` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `identity-builder-lead`
- `identity-builder-senior`
- `identity-builder-principal`
- `identity-builder-forensic`
- `identity-builder-pragmatic`
