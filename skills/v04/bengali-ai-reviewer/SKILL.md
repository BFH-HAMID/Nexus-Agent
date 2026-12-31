---
name: v04-bengali-ai-reviewer
description: Review procedure for bangla ai & localization (5 specialists
---

# Review — Bangla AI & Localization

Applies to the 5 `bengali-ai-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves Bangla NLP, tokenization, transliteration, i18n.
- You need a repeatable review workflow grounded in transformers, gettext, icu.
- The outcome must be judged by BLEU, coverage, encoding errors.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
4. Record the measurement for BLEU and coverage.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `transformers`: produce evidence
- `gettext`: validate a change
- `icu`: validate a change
- `whisper`: inspect state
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

- `bengali-ai-reviewer-lead`
- `bengali-ai-reviewer-senior`
- `bengali-ai-reviewer-principal`
- `bengali-ai-reviewer-forensic`
- `bengali-ai-reviewer-pragmatic`
