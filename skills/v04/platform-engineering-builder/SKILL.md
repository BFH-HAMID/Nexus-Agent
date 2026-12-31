---
name: v04-platform-engineering-builder
description: Implementation procedure for platform engineering (5 special
---

# Implementation — Platform Engineering

Applies to the 5 `platform-engineering-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves internal developer platform, golden paths, backstage, CI templates.
- You need a repeatable implementation workflow grounded in backstage, github actions, argocd.
- The outcome must be judged by lead time, deployment frequency, toil ratio.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for lead time and deployment frequency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `backstage`: produce evidence
- `github actions`: validate a change
- `argocd`: inspect state
- `crossplane`: inspect state
- `vault`: validate a change

## Verification checklist

- [ ] `lead time` checked against baseline
- [ ] `deployment frequency` checked against baseline
- [ ] `toil ratio` checked against baseline
- [ ] `developer satisfaction` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `platform-engineering-builder-lead`
- `platform-engineering-builder-senior`
- `platform-engineering-builder-principal`
- `platform-engineering-builder-forensic`
- `platform-engineering-builder-pragmatic`
