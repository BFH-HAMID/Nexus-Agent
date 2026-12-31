# Developer Experience: Capacity Forecasting

> Domain `developer-experience` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in developer experience.
Primary signals: time to first success, command errors, docs freshness, setup steps.

## Preconditions

- Current state of `CLI ergonomics` recorded with timestamp and owner.
- Current state of `onboarding` recorded with timestamp and owner.
- Current state of `templates` recorded with timestamp and owner.
- Current state of `docs-as-code` recorded with timestamp and owner.
- Current state of `feedback loops` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare CLI ergonomics using `typer`.
- Capture time to first success before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect onboarding using `mkdocs`.
- Capture command errors before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute templates using `devcontainer`.
- Capture docs freshness before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate docs-as-code using `just`.
- Capture setup steps before and after.
- Note any deviation from the expected state.

### 5. Record

- Record feedback loops using `pre-commit`.
- Capture time to first success before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `time to first success` improves | change is effective | proceed to next phase |
| `time to first success` regresses | hidden coupling in CLI ergonomics | pause and investigate |
| `time to first success` unchanged | typer did not affect the target | revisit hypothesis |

| `command errors` improves | change is effective | proceed to next phase |
| `command errors` regresses | hidden coupling in onboarding | pause and investigate |
| `command errors` unchanged | mkdocs did not affect the target | revisit hypothesis |

| `docs freshness` improves | change is effective | proceed to next phase |
| `docs freshness` regresses | hidden coupling in templates | pause and investigate |
| `docs freshness` unchanged | devcontainer did not affect the target | revisit hypothesis |

| `setup steps` improves | change is effective | proceed to next phase |
| `setup steps` regresses | hidden coupling in docs-as-code | pause and investigate |
| `setup steps` unchanged | just did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good CLI ergonomics state.
3. Re-measure time to first success and command errors and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

Developer Experience এ Capacity Forecasting করার আগে CLI ergonomics, onboarding, templates যাচাই করুন এবং time to first success, command errors এর বেসলাইন সংরক্ষণ করুন।
