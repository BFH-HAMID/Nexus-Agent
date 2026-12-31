---
name: v04-identity-reviewer
description: Review procedure for identity & access (5 specialists)
---

# Review — Identity & Access

Applies to the 5 `identity-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OAuth2, OIDC, SAML, RBAC.
- You need a repeatable review workflow grounded in keycloak, okta, vault.
- The outcome must be judged by  privilege creep, token lifetime, MFA coverage.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
4. Record the measurement for  privilege creep and token lifetime.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `keycloak`: enforce a guardrail
- `okta`: enforce a guardrail
- `vault`: validate a change
- `ldap`: produce evidence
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

- `identity-reviewer-lead`
- `identity-reviewer-senior`
- `identity-reviewer-principal`
- `identity-reviewer-forensic`
- `identity-reviewer-pragmatic`
