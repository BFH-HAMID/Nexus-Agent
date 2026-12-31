---
name: v04-platform-engineering-migrator
description: Migration procedure for platform engineering (5 specialists)
---

# Migration — Platform Engineering

Applies to the 5 `platform-engineering-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves internal developer platform, golden paths, backstage, CI templates.
- You need a repeatable migration workflow grounded in backstage, github actions, argocd.
- The outcome must be judged by lead time, deployment frequency, toil ratio.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for lead time and deployment frequency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `backstage`: validate a change
- `github actions`: produce evidence
- `argocd`: produce evidence
- `crossplane`: enforce a guardrail
- `vault`: produce evidence

## Verification checklist

- [ ] `lead time` checked against baseline
- [ ] `deployment frequency` checked against baseline
- [ ] `toil ratio` checked against baseline
- [ ] `developer satisfaction` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `platform-engineering-migrator-lead`
- `platform-engineering-migrator-senior`
- `platform-engineering-migrator-principal`
- `platform-engineering-migrator-forensic`
- `platform-engineering-migrator-pragmatic`
