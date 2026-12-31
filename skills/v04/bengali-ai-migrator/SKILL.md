---
name: v04-bengali-ai-migrator
description: Migration procedure for bangla ai & localization (5 speciali
---

# Migration — Bangla AI & Localization

Applies to the 5 `bengali-ai-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves Bangla NLP, tokenization, transliteration, i18n.
- You need a repeatable migration workflow grounded in transformers, gettext, icu.
- The outcome must be judged by BLEU, coverage, encoding errors.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for BLEU and coverage.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `transformers`: inspect state
- `gettext`: inspect state
- `icu`: inspect state
- `whisper`: produce evidence
- `espeak`: inspect state

## Verification checklist

- [ ] `BLEU` checked against baseline
- [ ] `coverage` checked against baseline
- [ ] `encoding errors` checked against baseline
- [ ] `RTL/ligature fidelity` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `bengali-ai-migrator-lead`
- `bengali-ai-migrator-senior`
- `bengali-ai-migrator-principal`
- `bengali-ai-migrator-forensic`
- `bengali-ai-migrator-pragmatic`
