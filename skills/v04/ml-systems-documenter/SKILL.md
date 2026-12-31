---
name: v04-ml-systems-documenter
description: Documentation procedure for ml systems (5 specialists)
---

# Documentation — ML Systems

Applies to the 5 `ml-systems-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves feature stores, model registry, drift, inference serving.
- You need a repeatable documentation workflow grounded in mlflow, feast, ray.
- The outcome must be judged by AUC, latency p99, drift score.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for AUC and latency p99.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mlflow`: validate a change
- `feast`: inspect state
- `ray`: inspect state
- `onnx`: validate a change
- `triton`: produce evidence

## Verification checklist

- [ ] `AUC` checked against baseline
- [ ] `latency p99` checked against baseline
- [ ] `drift score` checked against baseline
- [ ] `GPU utilization` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `ml-systems-documenter-lead`
- `ml-systems-documenter-senior`
- `ml-systems-documenter-principal`
- `ml-systems-documenter-forensic`
- `ml-systems-documenter-pragmatic`
