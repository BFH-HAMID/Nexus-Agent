---
name: v04-bengali-ai-auditor
description: Compliance procedure for bangla ai & localization (5 special
---

# Compliance — Bangla AI & Localization

Applies to the 5 `bengali-ai-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves Bangla NLP, tokenization, transliteration, i18n.
- You need a repeatable compliance workflow grounded in transformers, gettext, icu.
- The outcome must be judged by BLEU, coverage, encoding errors.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for BLEU and coverage.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `transformers`: inspect state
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

- `bengali-ai-auditor-lead`
- `bengali-ai-auditor-senior`
- `bengali-ai-auditor-principal`
- `bengali-ai-auditor-forensic`
- `bengali-ai-auditor-pragmatic`
