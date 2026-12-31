# Security Engineering: Capacity Forecasting

> Domain `security-engineering` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in security engineering.
Primary signals: CVE exposure, mean time to patch, privilege count, audit coverage.

## Preconditions

- Current state of `zero trust` recorded with timestamp and owner.
- Current state of `threat modeling` recorded with timestamp and owner.
- Current state of `SBOM` recorded with timestamp and owner.
- Current state of `supply chain` recorded with timestamp and owner.
- Current state of `secrets management` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare zero trust using `trivy`.
- Capture CVE exposure before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect threat modeling using `semgrep`.
- Capture mean time to patch before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute SBOM using `cosign`.
- Capture privilege count before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate supply chain using `vault`.
- Capture audit coverage before and after.
- Note any deviation from the expected state.

### 5. Record

- Record secrets management using `falco`.
- Capture CVE exposure before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `CVE exposure` improves | change is effective | proceed to next phase |
| `CVE exposure` regresses | hidden coupling in zero trust | pause and investigate |
| `CVE exposure` unchanged | trivy did not affect the target | revisit hypothesis |

| `mean time to patch` improves | change is effective | proceed to next phase |
| `mean time to patch` regresses | hidden coupling in threat modeling | pause and investigate |
| `mean time to patch` unchanged | semgrep did not affect the target | revisit hypothesis |

| `privilege count` improves | change is effective | proceed to next phase |
| `privilege count` regresses | hidden coupling in SBOM | pause and investigate |
| `privilege count` unchanged | cosign did not affect the target | revisit hypothesis |

| `audit coverage` improves | change is effective | proceed to next phase |
| `audit coverage` regresses | hidden coupling in supply chain | pause and investigate |
| `audit coverage` unchanged | vault did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good zero trust state.
3. Re-measure CVE exposure and mean time to patch and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

Security Engineering এ Capacity Forecasting করার আগে zero trust, threat modeling, SBOM যাচাই করুন এবং CVE exposure, mean time to patch এর বেসলাইন সংরক্ষণ করুন।
