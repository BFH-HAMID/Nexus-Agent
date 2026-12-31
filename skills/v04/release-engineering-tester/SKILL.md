---
name: v04-release-engineering-tester
description: Test procedure for release engineering (5 specialists)
---

# Test — Release Engineering

Applies to the 5 `release-engineering-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves release trains, canary, blue-green, feature flags.
- You need a repeatable test workflow grounded in argocd, spinnaker, github actions.
- The outcome must be judged by lead time, rollback time, change failure rate.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for lead time and rollback time.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `argocd`: produce evidence
- `spinnaker`: validate a change
- `github actions`: validate a change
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

- `release-engineering-tester-lead`
- `release-engineering-tester-senior`
- `release-engineering-tester-principal`
- `release-engineering-tester-forensic`
- `release-engineering-tester-pragmatic`
