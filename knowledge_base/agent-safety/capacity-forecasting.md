# Agent Safety: Capacity Forecasting

> Domain `agent-safety` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in agent safety.
Primary signals: escape rate, approval fatigue, blast radius, audit completeness.

## Preconditions

- Current state of `prompt injection` recorded with timestamp and owner.
- Current state of `sandboxing` recorded with timestamp and owner.
- Current state of `capability tokens` recorded with timestamp and owner.
- Current state of `approval gates` recorded with timestamp and owner.
- Current state of `untrusted data` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare prompt injection using `seccomp`.
- Capture escape rate before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect sandboxing using `firejail`.
- Capture approval fatigue before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute capability tokens using `docker`.
- Capture blast radius before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate approval gates using `policy engine`.
- Capture audit completeness before and after.
- Note any deviation from the expected state.

### 5. Record

- Record untrusted data using `audit log`.
- Capture escape rate before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `escape rate` improves | change is effective | proceed to next phase |
| `escape rate` regresses | hidden coupling in prompt injection | pause and investigate |
| `escape rate` unchanged | seccomp did not affect the target | revisit hypothesis |

| `approval fatigue` improves | change is effective | proceed to next phase |
| `approval fatigue` regresses | hidden coupling in sandboxing | pause and investigate |
| `approval fatigue` unchanged | firejail did not affect the target | revisit hypothesis |

| `blast radius` improves | change is effective | proceed to next phase |
| `blast radius` regresses | hidden coupling in capability tokens | pause and investigate |
| `blast radius` unchanged | docker did not affect the target | revisit hypothesis |

| `audit completeness` improves | change is effective | proceed to next phase |
| `audit completeness` regresses | hidden coupling in approval gates | pause and investigate |
| `audit completeness` unchanged | policy engine did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good prompt injection state.
3. Re-measure escape rate and approval fatigue and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

Agent Safety এ Capacity Forecasting করার আগে prompt injection, sandboxing, capability tokens যাচাই করুন এবং escape rate, approval fatigue এর বেসলাইন সংরক্ষণ করুন।
