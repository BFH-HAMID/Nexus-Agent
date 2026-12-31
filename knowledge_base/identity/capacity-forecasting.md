# Identity & Access: Capacity Forecasting

> Domain `identity` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in identity & access.
Primary signals:  privilege creep, token lifetime, MFA coverage, orphan accounts.

## Preconditions

- Current state of `OAuth2` recorded with timestamp and owner.
- Current state of `OIDC` recorded with timestamp and owner.
- Current state of `SAML` recorded with timestamp and owner.
- Current state of `RBAC` recorded with timestamp and owner.
- Current state of `ABAC` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare OAuth2 using `keycloak`.
- Capture  privilege creep before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect OIDC using `okta`.
- Capture token lifetime before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute SAML using `vault`.
- Capture MFA coverage before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate RBAC using `ldap`.
- Capture orphan accounts before and after.
- Note any deviation from the expected state.

### 5. Record

- Record ABAC using `jwt`.
- Capture  privilege creep before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| ` privilege creep` improves | change is effective | proceed to next phase |
| ` privilege creep` regresses | hidden coupling in OAuth2 | pause and investigate |
| ` privilege creep` unchanged | keycloak did not affect the target | revisit hypothesis |

| `token lifetime` improves | change is effective | proceed to next phase |
| `token lifetime` regresses | hidden coupling in OIDC | pause and investigate |
| `token lifetime` unchanged | okta did not affect the target | revisit hypothesis |

| `MFA coverage` improves | change is effective | proceed to next phase |
| `MFA coverage` regresses | hidden coupling in SAML | pause and investigate |
| `MFA coverage` unchanged | vault did not affect the target | revisit hypothesis |

| `orphan accounts` improves | change is effective | proceed to next phase |
| `orphan accounts` regresses | hidden coupling in RBAC | pause and investigate |
| `orphan accounts` unchanged | ldap did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good OAuth2 state.
3. Re-measure  privilege creep and token lifetime and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

Identity & Access এ Capacity Forecasting করার আগে OAuth2, OIDC, SAML যাচাই করুন এবং  privilege creep, token lifetime এর বেসলাইন সংরক্ষণ করুন।
