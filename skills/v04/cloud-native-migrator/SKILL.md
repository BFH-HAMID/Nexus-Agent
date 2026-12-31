---
name: v04-cloud-native-migrator
description: Migration procedure for cloud native (5 specialists)
---

# Migration — Cloud Native

Applies to the 5 `cloud-native-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves kubernetes, helm, service mesh, istio.
- You need a repeatable migration workflow grounded in kubectl, helm, terraform.
- The outcome must be judged by p99 latency, pod restarts, cost per namespace.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for p99 latency and pod restarts.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `kubectl`: inspect state
- `helm`: inspect state
- `terraform`: enforce a guardrail
- `kustomize`: produce evidence
- `argo`: produce evidence

## Verification checklist

- [ ] `p99 latency` checked against baseline
- [ ] `pod restarts` checked against baseline
- [ ] `cost per namespace` checked against baseline
- [ ] `SLO burn rate` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `cloud-native-migrator-lead`
- `cloud-native-migrator-senior`
- `cloud-native-migrator-principal`
- `cloud-native-migrator-forensic`
- `cloud-native-migrator-pragmatic`
