---
name: v04-identity-auditor
description: Compliance procedure for identity & access (5 specialists)
---

# Compliance — Identity & Access

Applies to the 5 `identity-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OAuth2, OIDC, SAML, RBAC.
- You need a repeatable compliance workflow grounded in keycloak, okta, vault.
- The outcome must be judged by  privilege creep, token lifetime, MFA coverage.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for  privilege creep and token lifetime.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `keycloak`: inspect state
- `okta`: validate a change
- `vault`: enforce a guardrail
- `ldap`: validate a change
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

- `identity-auditor-lead`
- `identity-auditor-senior`
- `identity-auditor-principal`
- `identity-auditor-forensic`
- `identity-auditor-pragmatic`
