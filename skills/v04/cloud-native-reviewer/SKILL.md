---
name: v04-cloud-native-reviewer
description: Review procedure for cloud native (5 specialists)
---

# Review — Cloud Native

Applies to the 5 `cloud-native-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves kubernetes, helm, service mesh, istio.
- You need a repeatable review workflow grounded in kubectl, helm, terraform.
- The outcome must be judged by p99 latency, pod restarts, cost per namespace.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
4. Record the measurement for p99 latency and pod restarts.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `kubectl`: enforce a guardrail
- `helm`: inspect state
- `terraform`: validate a change
- `kustomize`: enforce a guardrail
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

- `cloud-native-reviewer-lead`
- `cloud-native-reviewer-senior`
- `cloud-native-reviewer-principal`
- `cloud-native-reviewer-forensic`
- `cloud-native-reviewer-pragmatic`
