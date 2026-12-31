---
name: v04-bengali-ai-builder
description: Implementation procedure for bangla ai & localization (5 spe
---

# Implementation — Bangla AI & Localization

Applies to the 5 `bengali-ai-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves Bangla NLP, tokenization, transliteration, i18n.
- You need a repeatable implementation workflow grounded in transformers, gettext, icu.
- The outcome must be judged by BLEU, coverage, encoding errors.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for BLEU and coverage.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `transformers`: produce evidence
- `gettext`: enforce a guardrail
- `icu`: produce evidence
- `whisper`: produce evidence
- `espeak`: validate a change

## Verification checklist

- [ ] `BLEU` checked against baseline
- [ ] `coverage` checked against baseline
- [ ] `encoding errors` checked against baseline
- [ ] `RTL/ligature fidelity` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `bengali-ai-builder-lead`
- `bengali-ai-builder-senior`
- `bengali-ai-builder-principal`
- `bengali-ai-builder-forensic`
- `bengali-ai-builder-pragmatic`
