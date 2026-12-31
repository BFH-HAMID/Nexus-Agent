---
name: v04-cloud-native-hardener
description: Hardening procedure for cloud native (5 specialists)
---

# Hardening — Cloud Native

Applies to the 5 `cloud-native-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves kubernetes, helm, service mesh, istio.
- You need a repeatable hardening workflow grounded in kubectl, helm, terraform.
- The outcome must be judged by p99 latency, pod restarts, cost per namespace.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for p99 latency and pod restarts.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `kubectl`: inspect state
- `helm`: inspect state
- `terraform`: produce evidence
- `kustomize`: validate a change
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

- `cloud-native-hardener-lead`
- `cloud-native-hardener-senior`
- `cloud-native-hardener-principal`
- `cloud-native-hardener-forensic`
- `cloud-native-hardener-pragmatic`
