---
name: v04-bengali-ai-documenter
description: Documentation procedure for bangla ai & localization (5 spec
---

# Documentation — Bangla AI & Localization

Applies to the 5 `bengali-ai-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves Bangla NLP, tokenization, transliteration, i18n.
- You need a repeatable documentation workflow grounded in transformers, gettext, icu.
- The outcome must be judged by BLEU, coverage, encoding errors.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for BLEU and coverage.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `transformers`: produce evidence
- `gettext`: enforce a guardrail
- `icu`: validate a change
- `whisper`: inspect state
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

- `bengali-ai-documenter-lead`
- `bengali-ai-documenter-senior`
- `bengali-ai-documenter-principal`
- `bengali-ai-documenter-forensic`
- `bengali-ai-documenter-pragmatic`
