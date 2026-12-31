---
name: v04-release-engineering-auditor
description: Compliance procedure for release engineering (5 specialists)
---

# Compliance — Release Engineering

Applies to the 5 `release-engineering-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves release trains, canary, blue-green, feature flags.
- You need a repeatable compliance workflow grounded in argocd, spinnaker, github actions.
- The outcome must be judged by lead time, rollback time, change failure rate.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for lead time and rollback time.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `argocd`: enforce a guardrail
- `spinnaker`: validate a change
- `github actions`: validate a change
- `flipt`: inspect state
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

- `release-engineering-auditor-lead`
- `release-engineering-auditor-senior`
- `release-engineering-auditor-principal`
- `release-engineering-auditor-forensic`
- `release-engineering-auditor-pragmatic`
