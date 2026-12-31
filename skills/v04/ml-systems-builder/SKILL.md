---
name: v04-ml-systems-builder
description: Implementation procedure for ml systems (5 specialists)
---

# Implementation — ML Systems

Applies to the 5 `ml-systems-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves feature stores, model registry, drift, inference serving.
- You need a repeatable implementation workflow grounded in mlflow, feast, ray.
- The outcome must be judged by AUC, latency p99, drift score.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for AUC and latency p99.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mlflow`: enforce a guardrail
- `feast`: produce evidence
- `ray`: validate a change
- `onnx`: inspect state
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

- `ml-systems-builder-lead`
- `ml-systems-builder-senior`
- `ml-systems-builder-principal`
- `ml-systems-builder-forensic`
- `ml-systems-builder-pragmatic`
