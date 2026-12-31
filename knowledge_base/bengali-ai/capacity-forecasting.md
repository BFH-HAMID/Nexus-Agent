# Bangla AI & Localization: Capacity Forecasting

> Domain `bengali-ai` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in bangla ai & localization.
Primary signals: BLEU, coverage, encoding errors, RTL/ligature fidelity.

## Preconditions

- Current state of `Bangla NLP` recorded with timestamp and owner.
- Current state of `tokenization` recorded with timestamp and owner.
- Current state of `transliteration` recorded with timestamp and owner.
- Current state of `i18n` recorded with timestamp and owner.
- Current state of `font shaping` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare Bangla NLP using `transformers`.
- Capture BLEU before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect tokenization using `gettext`.
- Capture coverage before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute transliteration using `icu`.
- Capture encoding errors before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate i18n using `whisper`.
- Capture RTL/ligature fidelity before and after.
- Note any deviation from the expected state.

### 5. Record

- Record font shaping using `espeak`.
- Capture BLEU before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `BLEU` improves | change is effective | proceed to next phase |
| `BLEU` regresses | hidden coupling in Bangla NLP | pause and investigate |
| `BLEU` unchanged | transformers did not affect the target | revisit hypothesis |

| `coverage` improves | change is effective | proceed to next phase |
| `coverage` regresses | hidden coupling in tokenization | pause and investigate |
| `coverage` unchanged | gettext did not affect the target | revisit hypothesis |

| `encoding errors` improves | change is effective | proceed to next phase |
| `encoding errors` regresses | hidden coupling in transliteration | pause and investigate |
| `encoding errors` unchanged | icu did not affect the target | revisit hypothesis |

| `RTL/ligature fidelity` improves | change is effective | proceed to next phase |
| `RTL/ligature fidelity` regresses | hidden coupling in i18n | pause and investigate |
| `RTL/ligature fidelity` unchanged | whisper did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good Bangla NLP state.
3. Re-measure BLEU and coverage and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

Bangla AI & Localization এ Capacity Forecasting করার আগে Bangla NLP, tokenization, transliteration যাচাই করুন এবং BLEU, coverage এর বেসলাইন সংরক্ষণ করুন।
