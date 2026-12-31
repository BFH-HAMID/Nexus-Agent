---
name: v04-release-engineering-builder
description: Implementation procedure for release engineering (5 speciali
---

# Implementation — Release Engineering

Applies to the 5 `release-engineering-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves release trains, canary, blue-green, feature flags.
- You need a repeatable implementation workflow grounded in argocd, spinnaker, github actions.
- The outcome must be judged by lead time, rollback time, change failure rate.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for lead time and rollback time.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `argocd`: produce evidence
- `spinnaker`: enforce a guardrail
- `github actions`: inspect state
- `flipt`: validate a change
- `semver`: inspect state

## Verification checklist

- [ ] `lead time` checked against baseline
- [ ] `rollback time` checked against baseline
- [ ] `change failure rate` checked against baseline
- [ ] `flag debt` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `release-engineering-builder-lead`
- `release-engineering-builder-senior`
- `release-engineering-builder-principal`
- `release-engineering-builder-forensic`
- `release-engineering-builder-pragmatic`
