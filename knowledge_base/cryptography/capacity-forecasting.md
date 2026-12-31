# Cryptographic Engineering: Capacity Forecasting

> Domain `cryptography` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in cryptographic engineering.
Primary signals: key age, cipher agility, entropy, rotation coverage.

## Preconditions

- Current state of `key rotation` recorded with timestamp and owner.
- Current state of `AEAD` recorded with timestamp and owner.
- Current state of `TLS` recorded with timestamp and owner.
- Current state of `signing` recorded with timestamp and owner.
- Current state of `HSM` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare key rotation using `openssl`.
- Capture key age before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect AEAD using `age`.
- Capture cipher agility before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute TLS using `cosign`.
- Capture entropy before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate signing using `kms`.
- Capture rotation coverage before and after.
- Note any deviation from the expected state.

### 5. Record

- Record HSM using `libsodium`.
- Capture key age before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `key age` improves | change is effective | proceed to next phase |
| `key age` regresses | hidden coupling in key rotation | pause and investigate |
| `key age` unchanged | openssl did not affect the target | revisit hypothesis |

| `cipher agility` improves | change is effective | proceed to next phase |
| `cipher agility` regresses | hidden coupling in AEAD | pause and investigate |
| `cipher agility` unchanged | age did not affect the target | revisit hypothesis |

| `entropy` improves | change is effective | proceed to next phase |
| `entropy` regresses | hidden coupling in TLS | pause and investigate |
| `entropy` unchanged | cosign did not affect the target | revisit hypothesis |

| `rotation coverage` improves | change is effective | proceed to next phase |
| `rotation coverage` regresses | hidden coupling in signing | pause and investigate |
| `rotation coverage` unchanged | kms did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good key rotation state.
3. Re-measure key age and cipher agility and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

Cryptographic Engineering এ Capacity Forecasting করার আগে key rotation, AEAD, TLS যাচাই করুন এবং key age, cipher agility এর বেসলাইন সংরক্ষণ করুন।
