---
name: v04-cloud-native-architect
description: Architecture procedure for cloud native (5 specialists)
---

# Architecture — Cloud Native

Applies to the 5 `cloud-native-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves kubernetes, helm, service mesh, istio.
- You need a repeatable architecture workflow grounded in kubectl, helm, terraform.
- The outcome must be judged by p99 latency, pod restarts, cost per namespace.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for p99 latency and pod restarts.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `kubectl`: validate a change
- `helm`: enforce a guardrail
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

- `cloud-native-architect-lead`
- `cloud-native-architect-senior`
- `cloud-native-architect-principal`
- `cloud-native-architect-forensic`
- `cloud-native-architect-pragmatic`
