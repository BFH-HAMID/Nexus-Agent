---
name: v04-cloud-native-debugger
description: Diagnostics procedure for cloud native (5 specialists)
---

# Diagnostics — Cloud Native

Applies to the 5 `cloud-native-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves kubernetes, helm, service mesh, istio.
- You need a repeatable diagnostics workflow grounded in kubectl, helm, terraform.
- The outcome must be judged by p99 latency, pod restarts, cost per namespace.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for p99 latency and pod restarts.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `kubectl`: enforce a guardrail
- `helm`: validate a change
- `terraform`: validate a change
- `kustomize`: produce evidence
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

- `cloud-native-debugger-lead`
- `cloud-native-debugger-senior`
- `cloud-native-debugger-principal`
- `cloud-native-debugger-forensic`
- `cloud-native-debugger-pragmatic`
