---
name: v04-bengali-ai-tester
description: Test procedure for bangla ai & localization (5 specialists)
---

# Test — Bangla AI & Localization

Applies to the 5 `bengali-ai-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves Bangla NLP, tokenization, transliteration, i18n.
- You need a repeatable test workflow grounded in transformers, gettext, icu.
- The outcome must be judged by BLEU, coverage, encoding errors.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for BLEU and coverage.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `transformers`: inspect state
- `gettext`: enforce a guardrail
- `icu`: produce evidence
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

- `bengali-ai-tester-lead`
- `bengali-ai-tester-senior`
- `bengali-ai-tester-principal`
- `bengali-ai-tester-forensic`
- `bengali-ai-tester-pragmatic`
