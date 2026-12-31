---
name: v04-bengali-ai-architect
description: Architecture procedure for bangla ai & localization (5 speci
---

# Architecture — Bangla AI & Localization

Applies to the 5 `bengali-ai-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves Bangla NLP, tokenization, transliteration, i18n.
- You need a repeatable architecture workflow grounded in transformers, gettext, icu.
- The outcome must be judged by BLEU, coverage, encoding errors.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for BLEU and coverage.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `transformers`: inspect state
- `gettext`: produce evidence
- `icu`: enforce a guardrail
- `whisper`: enforce a guardrail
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

- `bengali-ai-architect-lead`
- `bengali-ai-architect-senior`
- `bengali-ai-architect-principal`
- `bengali-ai-architect-forensic`
- `bengali-ai-architect-pragmatic`
