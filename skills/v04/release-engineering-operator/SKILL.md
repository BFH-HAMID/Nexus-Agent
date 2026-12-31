---
name: v04-release-engineering-operator
description: Operations procedure for release engineering (5 specialists)
---

# Operations — Release Engineering

Applies to the 5 `release-engineering-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves release trains, canary, blue-green, feature flags.
- You need a repeatable operations workflow grounded in argocd, spinnaker, github actions.
- The outcome must be judged by lead time, rollback time, change failure rate.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for lead time and rollback time.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `argocd`: inspect state
- `spinnaker`: validate a change
- `github actions`: enforce a guardrail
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

- `release-engineering-operator-lead`
- `release-engineering-operator-senior`
- `release-engineering-operator-principal`
- `release-engineering-operator-forensic`
- `release-engineering-operator-pragmatic`
