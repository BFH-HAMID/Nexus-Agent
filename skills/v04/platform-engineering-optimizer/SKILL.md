---
name: v04-platform-engineering-optimizer
description: Performance procedure for platform engineering (5 specialist
---

# Performance — Platform Engineering

Applies to the 5 `platform-engineering-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves internal developer platform, golden paths, backstage, CI templates.
- You need a repeatable performance workflow grounded in backstage, github actions, argocd.
- The outcome must be judged by lead time, deployment frequency, toil ratio.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for lead time and deployment frequency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `backstage`: enforce a guardrail
- `github actions`: enforce a guardrail
- `argocd`: enforce a guardrail
- `crossplane`: inspect state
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

- `platform-engineering-optimizer-lead`
- `platform-engineering-optimizer-senior`
- `platform-engineering-optimizer-principal`
- `platform-engineering-optimizer-forensic`
- `platform-engineering-optimizer-pragmatic`
