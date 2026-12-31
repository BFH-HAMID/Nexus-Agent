---
name: v04-identity-tester
description: Test procedure for identity & access (5 specialists)
---

# Test — Identity & Access

Applies to the 5 `identity-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OAuth2, OIDC, SAML, RBAC.
- You need a repeatable test workflow grounded in keycloak, okta, vault.
- The outcome must be judged by  privilege creep, token lifetime, MFA coverage.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for  privilege creep and token lifetime.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `keycloak`: validate a change
- `okta`: enforce a guardrail
- `vault`: produce evidence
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

- `identity-tester-lead`
- `identity-tester-senior`
- `identity-tester-principal`
- `identity-tester-forensic`
- `identity-tester-pragmatic`
