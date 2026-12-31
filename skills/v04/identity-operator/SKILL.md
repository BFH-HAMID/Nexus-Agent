---
name: v04-identity-operator
description: Operations procedure for identity & access (5 specialists)
---

# Operations — Identity & Access

Applies to the 5 `identity-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OAuth2, OIDC, SAML, RBAC.
- You need a repeatable operations workflow grounded in keycloak, okta, vault.
- The outcome must be judged by  privilege creep, token lifetime, MFA coverage.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for  privilege creep and token lifetime.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `keycloak`: inspect state
- `okta`: inspect state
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

- `identity-operator-lead`
- `identity-operator-senior`
- `identity-operator-principal`
- `identity-operator-forensic`
- `identity-operator-pragmatic`
