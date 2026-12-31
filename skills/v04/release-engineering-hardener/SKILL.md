---
name: v04-release-engineering-hardener
description: Hardening procedure for release engineering (5 specialists)
---

# Hardening — Release Engineering

Applies to the 5 `release-engineering-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves release trains, canary, blue-green, feature flags.
- You need a repeatable hardening workflow grounded in argocd, spinnaker, github actions.
- The outcome must be judged by lead time, rollback time, change failure rate.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for lead time and rollback time.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `argocd`: inspect state
- `spinnaker`: produce evidence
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

- `release-engineering-hardener-lead`
- `release-engineering-hardener-senior`
- `release-engineering-hardener-principal`
- `release-engineering-hardener-forensic`
- `release-engineering-hardener-pragmatic`
