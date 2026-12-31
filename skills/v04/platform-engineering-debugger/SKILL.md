---
name: v04-platform-engineering-debugger
description: Diagnostics procedure for platform engineering (5 specialist
---

# Diagnostics — Platform Engineering

Applies to the 5 `platform-engineering-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves internal developer platform, golden paths, backstage, CI templates.
- You need a repeatable diagnostics workflow grounded in backstage, github actions, argocd.
- The outcome must be judged by lead time, deployment frequency, toil ratio.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for lead time and deployment frequency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `backstage`: produce evidence
- `github actions`: inspect state
- `argocd`: enforce a guardrail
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

- `platform-engineering-debugger-lead`
- `platform-engineering-debugger-senior`
- `platform-engineering-debugger-principal`
- `platform-engineering-debugger-forensic`
- `platform-engineering-debugger-pragmatic`
