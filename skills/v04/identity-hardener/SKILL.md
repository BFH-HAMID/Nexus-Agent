---
name: v04-identity-hardener
description: Hardening procedure for identity & access (5 specialists)
---

# Hardening — Identity & Access

Applies to the 5 `identity-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OAuth2, OIDC, SAML, RBAC.
- You need a repeatable hardening workflow grounded in keycloak, okta, vault.
- The outcome must be judged by  privilege creep, token lifetime, MFA coverage.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for  privilege creep and token lifetime.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `keycloak`: inspect state
- `okta`: produce evidence
- `vault`: validate a change
- `ldap`: inspect state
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

- `identity-hardener-lead`
- `identity-hardener-senior`
- `identity-hardener-principal`
- `identity-hardener-forensic`
- `identity-hardener-pragmatic`
