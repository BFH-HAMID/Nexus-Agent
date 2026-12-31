---
name: v04-release-engineering-architect
description: Architecture procedure for release engineering (5 specialist
---

# Architecture — Release Engineering

Applies to the 5 `release-engineering-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves release trains, canary, blue-green, feature flags.
- You need a repeatable architecture workflow grounded in argocd, spinnaker, github actions.
- The outcome must be judged by lead time, rollback time, change failure rate.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for lead time and rollback time.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `argocd`: enforce a guardrail
- `spinnaker`: validate a change
- `github actions`: validate a change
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

- `release-engineering-architect-lead`
- `release-engineering-architect-senior`
- `release-engineering-architect-principal`
- `release-engineering-architect-forensic`
- `release-engineering-architect-pragmatic`
