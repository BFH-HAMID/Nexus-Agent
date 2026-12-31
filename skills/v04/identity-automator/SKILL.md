---
name: v04-identity-automator
description: Automation procedure for identity & access (5 specialists)
---

# Automation — Identity & Access

Applies to the 5 `identity-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OAuth2, OIDC, SAML, RBAC.
- You need a repeatable automation workflow grounded in keycloak, okta, vault.
- The outcome must be judged by  privilege creep, token lifetime, MFA coverage.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for  privilege creep and token lifetime.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `keycloak`: produce evidence
- `okta`: enforce a guardrail
- `vault`: validate a change
- `ldap`: enforce a guardrail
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

- `identity-automator-lead`
- `identity-automator-senior`
- `identity-automator-principal`
- `identity-automator-forensic`
- `identity-automator-pragmatic`
