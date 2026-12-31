---
name: v04-bengali-ai-automator
description: Automation procedure for bangla ai & localization (5 special
---

# Automation — Bangla AI & Localization

Applies to the 5 `bengali-ai-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves Bangla NLP, tokenization, transliteration, i18n.
- You need a repeatable automation workflow grounded in transformers, gettext, icu.
- The outcome must be judged by BLEU, coverage, encoding errors.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for BLEU and coverage.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `transformers`: inspect state
- `gettext`: enforce a guardrail
- `icu`: validate a change
- `whisper`: produce evidence
- `espeak`: produce evidence

## Verification checklist

- [ ] `BLEU` checked against baseline
- [ ] `coverage` checked against baseline
- [ ] `encoding errors` checked against baseline
- [ ] `RTL/ligature fidelity` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `bengali-ai-automator-lead`
- `bengali-ai-automator-senior`
- `bengali-ai-automator-principal`
- `bengali-ai-automator-forensic`
- `bengali-ai-automator-pragmatic`
