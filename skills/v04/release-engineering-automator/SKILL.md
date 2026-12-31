---
name: v04-release-engineering-automator
description: Automation procedure for release engineering (5 specialists)
---

# Automation — Release Engineering

Applies to the 5 `release-engineering-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves release trains, canary, blue-green, feature flags.
- You need a repeatable automation workflow grounded in argocd, spinnaker, github actions.
- The outcome must be judged by lead time, rollback time, change failure rate.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for lead time and rollback time.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `argocd`: validate a change
- `spinnaker`: enforce a guardrail
- `github actions`: validate a change
- `flipt`: validate a change
- `semver`: produce evidence

## Verification checklist

- [ ] `lead time` checked against baseline
- [ ] `rollback time` checked against baseline
- [ ] `change failure rate` checked against baseline
- [ ] `flag debt` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `release-engineering-automator-lead`
- `release-engineering-automator-senior`
- `release-engineering-automator-principal`
- `release-engineering-automator-forensic`
- `release-engineering-automator-pragmatic`
