---
name: v04-platform-engineering-documenter
description: Documentation procedure for platform engineering (5 speciali
---

# Documentation — Platform Engineering

Applies to the 5 `platform-engineering-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves internal developer platform, golden paths, backstage, CI templates.
- You need a repeatable documentation workflow grounded in backstage, github actions, argocd.
- The outcome must be judged by lead time, deployment frequency, toil ratio.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for lead time and deployment frequency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `backstage`: validate a change
- `github actions`: produce evidence
- `argocd`: enforce a guardrail
- `crossplane`: inspect state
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

- `platform-engineering-documenter-lead`
- `platform-engineering-documenter-senior`
- `platform-engineering-documenter-principal`
- `platform-engineering-documenter-forensic`
- `platform-engineering-documenter-pragmatic`
