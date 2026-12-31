---
name: v04-platform-engineering-automator
description: Automation procedure for platform engineering (5 specialists
---

# Automation — Platform Engineering

Applies to the 5 `platform-engineering-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves internal developer platform, golden paths, backstage, CI templates.
- You need a repeatable automation workflow grounded in backstage, github actions, argocd.
- The outcome must be judged by lead time, deployment frequency, toil ratio.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for lead time and deployment frequency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `backstage`: validate a change
- `github actions`: inspect state
- `argocd`: produce evidence
- `crossplane`: produce evidence
- `vault`: enforce a guardrail

## Verification checklist

- [ ] `lead time` checked against baseline
- [ ] `deployment frequency` checked against baseline
- [ ] `toil ratio` checked against baseline
- [ ] `developer satisfaction` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `platform-engineering-automator-lead`
- `platform-engineering-automator-senior`
- `platform-engineering-automator-principal`
- `platform-engineering-automator-forensic`
- `platform-engineering-automator-pragmatic`
