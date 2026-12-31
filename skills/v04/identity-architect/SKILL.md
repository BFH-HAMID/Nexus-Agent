---
name: v04-identity-architect
description: Architecture procedure for identity & access (5 specialists)
---

# Architecture — Identity & Access

Applies to the 5 `identity-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OAuth2, OIDC, SAML, RBAC.
- You need a repeatable architecture workflow grounded in keycloak, okta, vault.
- The outcome must be judged by  privilege creep, token lifetime, MFA coverage.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for  privilege creep and token lifetime.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `keycloak`: enforce a guardrail
- `okta`: enforce a guardrail
- `vault`: validate a change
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

- `identity-architect-lead`
- `identity-architect-senior`
- `identity-architect-principal`
- `identity-architect-forensic`
- `identity-architect-pragmatic`
