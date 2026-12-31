---
name: v04-platform-engineering-operator
description: Operations procedure for platform engineering (5 specialists
---

# Operations — Platform Engineering

Applies to the 5 `platform-engineering-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves internal developer platform, golden paths, backstage, CI templates.
- You need a repeatable operations workflow grounded in backstage, github actions, argocd.
- The outcome must be judged by lead time, deployment frequency, toil ratio.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for lead time and deployment frequency.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `backstage`: validate a change
- `github actions`: produce evidence
- `argocd`: enforce a guardrail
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

- `platform-engineering-operator-lead`
- `platform-engineering-operator-senior`
- `platform-engineering-operator-principal`
- `platform-engineering-operator-forensic`
- `platform-engineering-operator-pragmatic`
