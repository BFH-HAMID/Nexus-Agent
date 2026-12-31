---
name: v04-ml-systems-automator
description: Automation procedure for ml systems (5 specialists)
---

# Automation — ML Systems

Applies to the 5 `ml-systems-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves feature stores, model registry, drift, inference serving.
- You need a repeatable automation workflow grounded in mlflow, feast, ray.
- The outcome must be judged by AUC, latency p99, drift score.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for AUC and latency p99.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mlflow`: produce evidence
- `feast`: validate a change
- `ray`: inspect state
- `onnx`: validate a change
- `triton`: enforce a guardrail

## Verification checklist

- [ ] `AUC` checked against baseline
- [ ] `latency p99` checked against baseline
- [ ] `drift score` checked against baseline
- [ ] `GPU utilization` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `ml-systems-automator-lead`
- `ml-systems-automator-senior`
- `ml-systems-automator-principal`
- `ml-systems-automator-forensic`
- `ml-systems-automator-pragmatic`
