---
name: v04-bengali-ai-optimizer
description: Performance procedure for bangla ai & localization (5 specia
---

# Performance — Bangla AI & Localization

Applies to the 5 `bengali-ai-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves Bangla NLP, tokenization, transliteration, i18n.
- You need a repeatable performance workflow grounded in transformers, gettext, icu.
- The outcome must be judged by BLEU, coverage, encoding errors.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for BLEU and coverage.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `transformers`: validate a change
- `gettext`: enforce a guardrail
- `icu`: validate a change
- `whisper`: enforce a guardrail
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

- `bengali-ai-optimizer-lead`
- `bengali-ai-optimizer-senior`
- `bengali-ai-optimizer-principal`
- `bengali-ai-optimizer-forensic`
- `bengali-ai-optimizer-pragmatic`
