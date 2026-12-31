---
name: v04-ml-systems-migrator
description: Migration procedure for ml systems (5 specialists)
---

# Migration — ML Systems

Applies to the 5 `ml-systems-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves feature stores, model registry, drift, inference serving.
- You need a repeatable migration workflow grounded in mlflow, feast, ray.
- The outcome must be judged by AUC, latency p99, drift score.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for AUC and latency p99.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mlflow`: inspect state
- `feast`: produce evidence
- `ray`: inspect state
- `onnx`: enforce a guardrail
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

- `ml-systems-migrator-lead`
- `ml-systems-migrator-senior`
- `ml-systems-migrator-principal`
- `ml-systems-migrator-forensic`
- `ml-systems-migrator-pragmatic`
