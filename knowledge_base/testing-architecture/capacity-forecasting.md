# Testing Architecture: Capacity Forecasting

> Domain `testing-architecture` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in testing architecture.
Primary signals: mutation score, flake rate, coverage, CI wall time.

## Preconditions

- Current state of `test pyramid` recorded with timestamp and owner.
- Current state of `property testing` recorded with timestamp and owner.
- Current state of `contract tests` recorded with timestamp and owner.
- Current state of `fixtures` recorded with timestamp and owner.
- Current state of `mutation testing` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare test pyramid using `pytest`.
- Capture mutation score before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect property testing using `hypothesis`.
- Capture flake rate before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute contract tests using `playwright`.
- Capture coverage before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate fixtures using `vitest`.
- Capture CI wall time before and after.
- Note any deviation from the expected state.

### 5. Record

- Record mutation testing using `mutmut`.
- Capture mutation score before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `mutation score` improves | change is effective | proceed to next phase |
| `mutation score` regresses | hidden coupling in test pyramid | pause and investigate |
| `mutation score` unchanged | pytest did not affect the target | revisit hypothesis |

| `flake rate` improves | change is effective | proceed to next phase |
| `flake rate` regresses | hidden coupling in property testing | pause and investigate |
| `flake rate` unchanged | hypothesis did not affect the target | revisit hypothesis |

| `coverage` improves | change is effective | proceed to next phase |
| `coverage` regresses | hidden coupling in contract tests | pause and investigate |
| `coverage` unchanged | playwright did not affect the target | revisit hypothesis |

| `CI wall time` improves | change is effective | proceed to next phase |
| `CI wall time` regresses | hidden coupling in fixtures | pause and investigate |
| `CI wall time` unchanged | vitest did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good test pyramid state.
3. Re-measure mutation score and flake rate and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

Testing Architecture এ Capacity Forecasting করার আগে test pyramid, property testing, contract tests যাচাই করুন এবং mutation score, flake rate এর বেসলাইন সংরক্ষণ করুন।
