---
name: v04-cloud-native-documenter
description: Documentation procedure for cloud native (5 specialists)
---

# Documentation — Cloud Native

Applies to the 5 `cloud-native-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves kubernetes, helm, service mesh, istio.
- You need a repeatable documentation workflow grounded in kubectl, helm, terraform.
- The outcome must be judged by p99 latency, pod restarts, cost per namespace.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for p99 latency and pod restarts.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `kubectl`: validate a change
- `helm`: inspect state
- `terraform`: produce evidence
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

- `cloud-native-documenter-lead`
- `cloud-native-documenter-senior`
- `cloud-native-documenter-principal`
- `cloud-native-documenter-forensic`
- `cloud-native-documenter-pragmatic`
