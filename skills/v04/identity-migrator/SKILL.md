---
name: v04-identity-migrator
description: Migration procedure for identity & access (5 specialists)
---

# Migration — Identity & Access

Applies to the 5 `identity-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OAuth2, OIDC, SAML, RBAC.
- You need a repeatable migration workflow grounded in keycloak, okta, vault.
- The outcome must be judged by  privilege creep, token lifetime, MFA coverage.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for  privilege creep and token lifetime.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `keycloak`: enforce a guardrail
- `okta`: produce evidence
- `vault`: produce evidence
- `ldap`: inspect state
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

- `identity-migrator-lead`
- `identity-migrator-senior`
- `identity-migrator-principal`
- `identity-migrator-forensic`
- `identity-migrator-pragmatic`
