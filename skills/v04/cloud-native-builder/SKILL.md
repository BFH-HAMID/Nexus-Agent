---
name: v04-cloud-native-builder
description: Implementation procedure for cloud native (5 specialists)
---

# Implementation — Cloud Native

Applies to the 5 `cloud-native-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves kubernetes, helm, service mesh, istio.
- You need a repeatable implementation workflow grounded in kubectl, helm, terraform.
- The outcome must be judged by p99 latency, pod restarts, cost per namespace.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for p99 latency and pod restarts.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `kubectl`: inspect state
- `helm`: enforce a guardrail
- `terraform`: enforce a guardrail
- `kustomize`: produce evidence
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

- `cloud-native-builder-lead`
- `cloud-native-builder-senior`
- `cloud-native-builder-principal`
- `cloud-native-builder-forensic`
- `cloud-native-builder-pragmatic`
