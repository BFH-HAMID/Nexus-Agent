---
name: v04-ml-systems-architect
description: Architecture procedure for ml systems (5 specialists)
---

# Architecture — ML Systems

Applies to the 5 `ml-systems-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves feature stores, model registry, drift, inference serving.
- You need a repeatable architecture workflow grounded in mlflow, feast, ray.
- The outcome must be judged by AUC, latency p99, drift score.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for AUC and latency p99.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mlflow`: enforce a guardrail
- `feast`: inspect state
- `ray`: produce evidence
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

- `ml-systems-architect-lead`
- `ml-systems-architect-senior`
- `ml-systems-architect-principal`
- `ml-systems-architect-forensic`
- `ml-systems-architect-pragmatic`
