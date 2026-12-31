# Application Security: Capacity Forecasting

> Domain `appsec` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in application security.
Primary signals: finding precision, critical vulns, patch SLA, false positive rate.

## Preconditions

- Current state of `OWASP` recorded with timestamp and owner.
- Current state of `SAST` recorded with timestamp and owner.
- Current state of `DAST` recorded with timestamp and owner.
- Current state of `SSRF` recorded with timestamp and owner.
- Current state of `XSS` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare OWASP using `semgrep`.
- Capture finding precision before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect SAST using `bandit`.
- Capture critical vulns before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute DAST using `zap`.
- Capture patch SLA before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate SSRF using `burp`.
- Capture false positive rate before and after.
- Note any deviation from the expected state.

### 5. Record

- Record XSS using `codeql`.
- Capture finding precision before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `finding precision` improves | change is effective | proceed to next phase |
| `finding precision` regresses | hidden coupling in OWASP | pause and investigate |
| `finding precision` unchanged | semgrep did not affect the target | revisit hypothesis |

| `critical vulns` improves | change is effective | proceed to next phase |
| `critical vulns` regresses | hidden coupling in SAST | pause and investigate |
| `critical vulns` unchanged | bandit did not affect the target | revisit hypothesis |

| `patch SLA` improves | change is effective | proceed to next phase |
| `patch SLA` regresses | hidden coupling in DAST | pause and investigate |
| `patch SLA` unchanged | zap did not affect the target | revisit hypothesis |

| `false positive rate` improves | change is effective | proceed to next phase |
| `false positive rate` regresses | hidden coupling in SSRF | pause and investigate |
| `false positive rate` unchanged | burp did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good OWASP state.
3. Re-measure finding precision and critical vulns and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

Application Security এ Capacity Forecasting করার আগে OWASP, SAST, DAST যাচাই করুন এবং finding precision, critical vulns এর বেসলাইন সংরক্ষণ করুন।
