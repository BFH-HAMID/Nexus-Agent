---
name: v04-bengali-ai-hardener
description: Hardening procedure for bangla ai & localization (5 speciali
---

# Hardening — Bangla AI & Localization

Applies to the 5 `bengali-ai-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves Bangla NLP, tokenization, transliteration, i18n.
- You need a repeatable hardening workflow grounded in transformers, gettext, icu.
- The outcome must be judged by BLEU, coverage, encoding errors.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for BLEU and coverage.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `transformers`: produce evidence
- `gettext`: enforce a guardrail
- `icu`: inspect state
- `whisper`: enforce a guardrail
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

- `bengali-ai-hardener-lead`
- `bengali-ai-hardener-senior`
- `bengali-ai-hardener-principal`
- `bengali-ai-hardener-forensic`
- `bengali-ai-hardener-pragmatic`
