---
name: v04-bengali-ai-operator
description: Operations procedure for bangla ai & localization (5 special
---

# Operations — Bangla AI & Localization

Applies to the 5 `bengali-ai-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves Bangla NLP, tokenization, transliteration, i18n.
- You need a repeatable operations workflow grounded in transformers, gettext, icu.
- The outcome must be judged by BLEU, coverage, encoding errors.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for BLEU and coverage.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `transformers`: validate a change
- `gettext`: inspect state
- `icu`: inspect state
- `whisper`: inspect state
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

- `bengali-ai-operator-lead`
- `bengali-ai-operator-senior`
- `bengali-ai-operator-principal`
- `bengali-ai-operator-forensic`
- `bengali-ai-operator-pragmatic`
