---
name: v04-release-engineering-optimizer
description: Performance procedure for release engineering (5 specialists
---

# Performance — Release Engineering

Applies to the 5 `release-engineering-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves release trains, canary, blue-green, feature flags.
- You need a repeatable performance workflow grounded in argocd, spinnaker, github actions.
- The outcome must be judged by lead time, rollback time, change failure rate.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for lead time and rollback time.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `argocd`: validate a change
- `spinnaker`: produce evidence
- `github actions`: inspect state
- `flipt`: validate a change
- `semver`: enforce a guardrail

## Verification checklist

- [ ] `lead time` checked against baseline
- [ ] `rollback time` checked against baseline
- [ ] `change failure rate` checked against baseline
- [ ] `flag debt` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `release-engineering-optimizer-lead`
- `release-engineering-optimizer-senior`
- `release-engineering-optimizer-principal`
- `release-engineering-optimizer-forensic`
- `release-engineering-optimizer-pragmatic`
