---
name: v04-ml-systems-optimizer
description: Performance procedure for ml systems (5 specialists)
---

# Performance — ML Systems

Applies to the 5 `ml-systems-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves feature stores, model registry, drift, inference serving.
- You need a repeatable performance workflow grounded in mlflow, feast, ray.
- The outcome must be judged by AUC, latency p99, drift score.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for AUC and latency p99.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mlflow`: validate a change
- `feast`: produce evidence
- `ray`: produce evidence
- `onnx`: produce evidence
- `triton`: validate a change

## Verification checklist

- [ ] `AUC` checked against baseline
- [ ] `latency p99` checked against baseline
- [ ] `drift score` checked against baseline
- [ ] `GPU utilization` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `ml-systems-optimizer-lead`
- `ml-systems-optimizer-senior`
- `ml-systems-optimizer-principal`
- `ml-systems-optimizer-forensic`
- `ml-systems-optimizer-pragmatic`
