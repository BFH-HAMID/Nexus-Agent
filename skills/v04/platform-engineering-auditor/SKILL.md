---
name: v04-platform-engineering-auditor
description: Compliance procedure for platform engineering (5 specialists
---

# Compliance — Platform Engineering

Applies to the 5 `platform-engineering-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves internal developer platform, golden paths, backstage, CI templates.
- You need a repeatable compliance workflow grounded in backstage, github actions, argocd.
- The outcome must be judged by lead time, deployment frequency, toil ratio.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for lead time and deployment frequency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `backstage`: enforce a guardrail
- `github actions`: produce evidence
- `argocd`: produce evidence
- `crossplane`: inspect state
- `vault`: inspect state

## Verification checklist

- [ ] `lead time` checked against baseline
- [ ] `deployment frequency` checked against baseline
- [ ] `toil ratio` checked against baseline
- [ ] `developer satisfaction` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `platform-engineering-auditor-lead`
- `platform-engineering-auditor-senior`
- `platform-engineering-auditor-principal`
- `platform-engineering-auditor-forensic`
- `platform-engineering-auditor-pragmatic`
