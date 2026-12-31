---
name: v04-ml-systems-debugger
description: Diagnostics procedure for ml systems (5 specialists)
---

# Diagnostics — ML Systems

Applies to the 5 `ml-systems-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves feature stores, model registry, drift, inference serving.
- You need a repeatable diagnostics workflow grounded in mlflow, feast, ray.
- The outcome must be judged by AUC, latency p99, drift score.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for AUC and latency p99.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mlflow`: enforce a guardrail
- `feast`: enforce a guardrail
- `ray`: inspect state
- `onnx`: inspect state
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

- `ml-systems-debugger-lead`
- `ml-systems-debugger-senior`
- `ml-systems-debugger-principal`
- `ml-systems-debugger-forensic`
- `ml-systems-debugger-pragmatic`
