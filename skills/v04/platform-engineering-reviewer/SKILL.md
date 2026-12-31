---
name: v04-platform-engineering-reviewer
description: Review procedure for platform engineering (5 specialists)
---

# Review — Platform Engineering

Applies to the 5 `platform-engineering-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves internal developer platform, golden paths, backstage, CI templates.
- You need a repeatable review workflow grounded in backstage, github actions, argocd.
- The outcome must be judged by lead time, deployment frequency, toil ratio.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
4. Record the measurement for lead time and deployment frequency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `backstage`: validate a change
- `github actions`: inspect state
- `argocd`: enforce a guardrail
- `crossplane`: enforce a guardrail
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

- `platform-engineering-reviewer-lead`
- `platform-engineering-reviewer-senior`
- `platform-engineering-reviewer-principal`
- `platform-engineering-reviewer-forensic`
- `platform-engineering-reviewer-pragmatic`
