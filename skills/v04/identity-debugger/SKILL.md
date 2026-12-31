---
name: v04-identity-debugger
description: Diagnostics procedure for identity & access (5 specialists)
---

# Diagnostics — Identity & Access

Applies to the 5 `identity-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OAuth2, OIDC, SAML, RBAC.
- You need a repeatable diagnostics workflow grounded in keycloak, okta, vault.
- The outcome must be judged by  privilege creep, token lifetime, MFA coverage.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for  privilege creep and token lifetime.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `keycloak`: produce evidence
- `okta`: enforce a guardrail
- `vault`: inspect state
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

- `identity-debugger-lead`
- `identity-debugger-senior`
- `identity-debugger-principal`
- `identity-debugger-forensic`
- `identity-debugger-pragmatic`
