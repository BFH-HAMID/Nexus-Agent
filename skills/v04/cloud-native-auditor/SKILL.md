---
name: v04-cloud-native-auditor
description: Compliance procedure for cloud native (5 specialists)
---

# Compliance — Cloud Native

Applies to the 5 `cloud-native-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves kubernetes, helm, service mesh, istio.
- You need a repeatable compliance workflow grounded in kubectl, helm, terraform.
- The outcome must be judged by p99 latency, pod restarts, cost per namespace.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for p99 latency and pod restarts.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `kubectl`: validate a change
- `helm`: enforce a guardrail
- `terraform`: inspect state
- `kustomize`: enforce a guardrail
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

- `cloud-native-auditor-lead`
- `cloud-native-auditor-senior`
- `cloud-native-auditor-principal`
- `cloud-native-auditor-forensic`
- `cloud-native-auditor-pragmatic`
