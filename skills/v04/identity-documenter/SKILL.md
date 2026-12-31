---
name: v04-identity-documenter
description: Documentation procedure for identity & access (5 specialists
---

# Documentation — Identity & Access

Applies to the 5 `identity-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OAuth2, OIDC, SAML, RBAC.
- You need a repeatable documentation workflow grounded in keycloak, okta, vault.
- The outcome must be judged by  privilege creep, token lifetime, MFA coverage.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for  privilege creep and token lifetime.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `keycloak`: enforce a guardrail
- `okta`: inspect state
- `vault`: enforce a guardrail
- `ldap`: produce evidence
- `jwt`: validate a change

## Verification checklist

- [ ] ` privilege creep` checked against baseline
- [ ] `token lifetime` checked against baseline
- [ ] `MFA coverage` checked against baseline
- [ ] `orphan accounts` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `identity-documenter-lead`
- `identity-documenter-senior`
- `identity-documenter-principal`
- `identity-documenter-forensic`
- `identity-documenter-pragmatic`
