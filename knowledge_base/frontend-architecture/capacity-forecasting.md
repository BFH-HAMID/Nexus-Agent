# Frontend Architecture: Capacity Forecasting

> Domain `frontend-architecture` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in frontend architecture.
Primary signals: LCP, INP, CLS, bundle size.

## Preconditions

- Current state of `component boundaries` recorded with timestamp and owner.
- Current state of `state management` recorded with timestamp and owner.
- Current state of `accessibility` recorded with timestamp and owner.
- Current state of `bundling` recorded with timestamp and owner.
- Current state of `SSR` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare component boundaries using `react`.
- Capture LCP before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect state management using `next.js`.
- Capture INP before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute accessibility using `vite`.
- Capture CLS before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate bundling using `playwright`.
- Capture bundle size before and after.
- Note any deviation from the expected state.

### 5. Record

- Record SSR using `axe`.
- Capture a11y score before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `LCP` improves | change is effective | proceed to next phase |
| `LCP` regresses | hidden coupling in component boundaries | pause and investigate |
| `LCP` unchanged | react did not affect the target | revisit hypothesis |

| `INP` improves | change is effective | proceed to next phase |
| `INP` regresses | hidden coupling in state management | pause and investigate |
| `INP` unchanged | next.js did not affect the target | revisit hypothesis |

| `CLS` improves | change is effective | proceed to next phase |
| `CLS` regresses | hidden coupling in accessibility | pause and investigate |
| `CLS` unchanged | vite did not affect the target | revisit hypothesis |

| `bundle size` improves | change is effective | proceed to next phase |
| `bundle size` regresses | hidden coupling in bundling | pause and investigate |
| `bundle size` unchanged | playwright did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good component boundaries state.
3. Re-measure LCP and INP and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

Frontend Architecture এ Capacity Forecasting করার আগে component boundaries, state management, accessibility যাচাই করুন এবং LCP, INP এর বেসলাইন সংরক্ষণ করুন।
