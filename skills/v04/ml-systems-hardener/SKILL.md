---
name: v04-ml-systems-hardener
description: Hardening procedure for ml systems (5 specialists)
---

# Hardening — ML Systems

Applies to the 5 `ml-systems-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves feature stores, model registry, drift, inference serving.
- You need a repeatable hardening workflow grounded in mlflow, feast, ray.
- The outcome must be judged by AUC, latency p99, drift score.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for AUC and latency p99.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mlflow`: validate a change
- `feast`: validate a change
- `ray`: validate a change
- `onnx`: produce evidence
- `triton`: inspect state

## Verification checklist

- [ ] `AUC` checked against baseline
- [ ] `latency p99` checked against baseline
- [ ] `drift score` checked against baseline
- [ ] `GPU utilization` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `ml-systems-hardener-lead`
- `ml-systems-hardener-senior`
- `ml-systems-hardener-principal`
- `ml-systems-hardener-forensic`
- `ml-systems-hardener-pragmatic`
