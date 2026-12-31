---
name: v04-bengali-ai-debugger
description: Diagnostics procedure for bangla ai & localization (5 specia
---

# Diagnostics — Bangla AI & Localization

Applies to the 5 `bengali-ai-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves Bangla NLP, tokenization, transliteration, i18n.
- You need a repeatable diagnostics workflow grounded in transformers, gettext, icu.
- The outcome must be judged by BLEU, coverage, encoding errors.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for BLEU and coverage.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `transformers`: enforce a guardrail
- `gettext`: produce evidence
- `icu`: enforce a guardrail
- `whisper`: produce evidence
- `espeak`: enforce a guardrail

## Verification checklist

- [ ] `BLEU` checked against baseline
- [ ] `coverage` checked against baseline
- [ ] `encoding errors` checked against baseline
- [ ] `RTL/ligature fidelity` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `bengali-ai-debugger-lead`
- `bengali-ai-debugger-senior`
- `bengali-ai-debugger-principal`
- `bengali-ai-debugger-forensic`
- `bengali-ai-debugger-pragmatic`
