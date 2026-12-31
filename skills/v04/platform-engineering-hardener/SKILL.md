---
name: v04-platform-engineering-hardener
description: Hardening procedure for platform engineering (5 specialists)
---

# Hardening — Platform Engineering

Applies to the 5 `platform-engineering-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves internal developer platform, golden paths, backstage, CI templates.
- You need a repeatable hardening workflow grounded in backstage, github actions, argocd.
- The outcome must be judged by lead time, deployment frequency, toil ratio.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for lead time and deployment frequency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `backstage`: enforce a guardrail
- `github actions`: inspect state
- `argocd`: inspect state
- `crossplane`: produce evidence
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

- `platform-engineering-hardener-lead`
- `platform-engineering-hardener-senior`
- `platform-engineering-hardener-principal`
- `platform-engineering-hardener-forensic`
- `platform-engineering-hardener-pragmatic`
