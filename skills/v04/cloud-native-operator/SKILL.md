---
name: v04-cloud-native-operator
description: Operations procedure for cloud native (5 specialists)
---

# Operations — Cloud Native

Applies to the 5 `cloud-native-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves kubernetes, helm, service mesh, istio.
- You need a repeatable operations workflow grounded in kubectl, helm, terraform.
- The outcome must be judged by p99 latency, pod restarts, cost per namespace.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for p99 latency and pod restarts.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `kubectl`: validate a change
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

- `cloud-native-operator-lead`
- `cloud-native-operator-senior`
- `cloud-native-operator-principal`
- `cloud-native-operator-forensic`
- `cloud-native-operator-pragmatic`
