---
name: v04-release-engineering-reviewer
description: Review procedure for release engineering (5 specialists)
---

# Review — Release Engineering

Applies to the 5 `release-engineering-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves release trains, canary, blue-green, feature flags.
- You need a repeatable review workflow grounded in argocd, spinnaker, github actions.
- The outcome must be judged by lead time, rollback time, change failure rate.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
4. Record the measurement for lead time and rollback time.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `argocd`: produce evidence
- `spinnaker`: produce evidence
- `github actions`: produce evidence
- `flipt`: enforce a guardrail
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

- `release-engineering-reviewer-lead`
- `release-engineering-reviewer-senior`
- `release-engineering-reviewer-principal`
- `release-engineering-reviewer-forensic`
- `release-engineering-reviewer-pragmatic`
