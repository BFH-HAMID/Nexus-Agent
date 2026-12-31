---
name: v04-release-engineering-debugger
description: Diagnostics procedure for release engineering (5 specialists
---

# Diagnostics — Release Engineering

Applies to the 5 `release-engineering-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves release trains, canary, blue-green, feature flags.
- You need a repeatable diagnostics workflow grounded in argocd, spinnaker, github actions.
- The outcome must be judged by lead time, rollback time, change failure rate.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for lead time and rollback time.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `argocd`: produce evidence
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

- `release-engineering-debugger-lead`
- `release-engineering-debugger-senior`
- `release-engineering-debugger-principal`
- `release-engineering-debugger-forensic`
- `release-engineering-debugger-pragmatic`
