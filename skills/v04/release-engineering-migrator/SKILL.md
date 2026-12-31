---
name: v04-release-engineering-migrator
description: Migration procedure for release engineering (5 specialists)
---

# Migration — Release Engineering

Applies to the 5 `release-engineering-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves release trains, canary, blue-green, feature flags.
- You need a repeatable migration workflow grounded in argocd, spinnaker, github actions.
- The outcome must be judged by lead time, rollback time, change failure rate.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for lead time and rollback time.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `argocd`: inspect state
- `spinnaker`: enforce a guardrail
- `github actions`: validate a change
- `flipt`: produce evidence
- `semver`: validate a change

## Verification checklist

- [ ] `lead time` checked against baseline
- [ ] `rollback time` checked against baseline
- [ ] `change failure rate` checked against baseline
- [ ] `flag debt` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `release-engineering-migrator-lead`
- `release-engineering-migrator-senior`
- `release-engineering-migrator-principal`
- `release-engineering-migrator-forensic`
- `release-engineering-migrator-pragmatic`
