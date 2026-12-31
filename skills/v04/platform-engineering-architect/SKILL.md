---
name: v04-platform-engineering-architect
description: Architecture procedure for platform engineering (5 specialis
---

# Architecture — Platform Engineering

Applies to the 5 `platform-engineering-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves internal developer platform, golden paths, backstage, CI templates.
- You need a repeatable architecture workflow grounded in backstage, github actions, argocd.
- The outcome must be judged by lead time, deployment frequency, toil ratio.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for lead time and deployment frequency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `backstage`: inspect state
- `github actions`: enforce a guardrail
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

- `platform-engineering-architect-lead`
- `platform-engineering-architect-senior`
- `platform-engineering-architect-principal`
- `platform-engineering-architect-forensic`
- `platform-engineering-architect-pragmatic`
