---
name: v04-cloud-native-tester
description: Test procedure for cloud native (5 specialists)
---

# Test — Cloud Native

Applies to the 5 `cloud-native-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves kubernetes, helm, service mesh, istio.
- You need a repeatable test workflow grounded in kubectl, helm, terraform.
- The outcome must be judged by p99 latency, pod restarts, cost per namespace.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for p99 latency and pod restarts.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `kubectl`: produce evidence
- `helm`: validate a change
- `terraform`: produce evidence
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

- `cloud-native-tester-lead`
- `cloud-native-tester-senior`
- `cloud-native-tester-principal`
- `cloud-native-tester-forensic`
- `cloud-native-tester-pragmatic`
