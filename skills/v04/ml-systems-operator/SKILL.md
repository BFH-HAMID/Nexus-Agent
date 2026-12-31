---
name: v04-ml-systems-operator
description: Operations procedure for ml systems (5 specialists)
---

# Operations — ML Systems

Applies to the 5 `ml-systems-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves feature stores, model registry, drift, inference serving.
- You need a repeatable operations workflow grounded in mlflow, feast, ray.
- The outcome must be judged by AUC, latency p99, drift score.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for AUC and latency p99.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mlflow`: enforce a guardrail
- `feast`: validate a change
- `ray`: enforce a guardrail
- `onnx`: enforce a guardrail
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

- `ml-systems-operator-lead`
- `ml-systems-operator-senior`
- `ml-systems-operator-principal`
- `ml-systems-operator-forensic`
- `ml-systems-operator-pragmatic`
