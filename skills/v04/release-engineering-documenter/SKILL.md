---
name: v04-release-engineering-documenter
description: Documentation procedure for release engineering (5 specialis
---

# Documentation — Release Engineering

Applies to the 5 `release-engineering-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves release trains, canary, blue-green, feature flags.
- You need a repeatable documentation workflow grounded in argocd, spinnaker, github actions.
- The outcome must be judged by lead time, rollback time, change failure rate.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for lead time and rollback time.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `argocd`: enforce a guardrail
- `spinnaker`: enforce a guardrail
- `github actions`: inspect state
- `flipt`: enforce a guardrail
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

- `release-engineering-documenter-lead`
- `release-engineering-documenter-senior`
- `release-engineering-documenter-principal`
- `release-engineering-documenter-forensic`
- `release-engineering-documenter-pragmatic`
