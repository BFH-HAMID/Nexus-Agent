---
name: v04-ml-systems-auditor
description: Compliance procedure for ml systems (5 specialists)
---

# Compliance — ML Systems

Applies to the 5 `ml-systems-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves feature stores, model registry, drift, inference serving.
- You need a repeatable compliance workflow grounded in mlflow, feast, ray.
- The outcome must be judged by AUC, latency p99, drift score.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for AUC and latency p99.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mlflow`: validate a change
- `feast`: enforce a guardrail
- `ray`: produce evidence
- `onnx`: validate a change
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

- `ml-systems-auditor-lead`
- `ml-systems-auditor-senior`
- `ml-systems-auditor-principal`
- `ml-systems-auditor-forensic`
- `ml-systems-auditor-pragmatic`
