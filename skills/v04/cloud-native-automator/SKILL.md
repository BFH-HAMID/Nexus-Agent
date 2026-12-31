---
name: v04-cloud-native-automator
description: Automation procedure for cloud native (5 specialists)
---

# Automation — Cloud Native

Applies to the 5 `cloud-native-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves kubernetes, helm, service mesh, istio.
- You need a repeatable automation workflow grounded in kubectl, helm, terraform.
- The outcome must be judged by p99 latency, pod restarts, cost per namespace.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for p99 latency and pod restarts.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `kubectl`: produce evidence
- `helm`: inspect state
- `terraform`: validate a change
- `kustomize`: inspect state
- `argo`: enforce a guardrail

## Verification checklist

- [ ] `p99 latency` checked against baseline
- [ ] `pod restarts` checked against baseline
- [ ] `cost per namespace` checked against baseline
- [ ] `SLO burn rate` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `cloud-native-automator-lead`
- `cloud-native-automator-senior`
- `cloud-native-automator-principal`
- `cloud-native-automator-forensic`
- `cloud-native-automator-pragmatic`
