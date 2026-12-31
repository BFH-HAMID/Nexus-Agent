---
name: v04-cloud-native-optimizer
description: Performance procedure for cloud native (5 specialists)
---

# Performance — Cloud Native

Applies to the 5 `cloud-native-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves kubernetes, helm, service mesh, istio.
- You need a repeatable performance workflow grounded in kubectl, helm, terraform.
- The outcome must be judged by p99 latency, pod restarts, cost per namespace.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for p99 latency and pod restarts.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `kubectl`: inspect state
- `helm`: produce evidence
- `terraform`: inspect state
- `kustomize`: validate a change
- `argo`: validate a change

## Verification checklist

- [ ] `p99 latency` checked against baseline
- [ ] `pod restarts` checked against baseline
- [ ] `cost per namespace` checked against baseline
- [ ] `SLO burn rate` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `cloud-native-optimizer-lead`
- `cloud-native-optimizer-senior`
- `cloud-native-optimizer-principal`
- `cloud-native-optimizer-forensic`
- `cloud-native-optimizer-pragmatic`
