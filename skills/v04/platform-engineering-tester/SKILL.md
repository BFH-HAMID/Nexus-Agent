---
name: v04-platform-engineering-tester
description: Test procedure for platform engineering (5 specialists)
---

# Test — Platform Engineering

Applies to the 5 `platform-engineering-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves internal developer platform, golden paths, backstage, CI templates.
- You need a repeatable test workflow grounded in backstage, github actions, argocd.
- The outcome must be judged by lead time, deployment frequency, toil ratio.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for lead time and deployment frequency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `backstage`: enforce a guardrail
- `github actions`: validate a change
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

- `platform-engineering-tester-lead`
- `platform-engineering-tester-senior`
- `platform-engineering-tester-principal`
- `platform-engineering-tester-forensic`
- `platform-engineering-tester-pragmatic`
