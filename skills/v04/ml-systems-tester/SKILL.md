---
name: v04-ml-systems-tester
description: Test procedure for ml systems (5 specialists)
---

# Test — ML Systems

Applies to the 5 `ml-systems-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves feature stores, model registry, drift, inference serving.
- You need a repeatable test workflow grounded in mlflow, feast, ray.
- The outcome must be judged by AUC, latency p99, drift score.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for AUC and latency p99.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mlflow`: produce evidence
- `feast`: enforce a guardrail
- `ray`: inspect state
- `onnx`: enforce a guardrail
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

- `ml-systems-tester-lead`
- `ml-systems-tester-senior`
- `ml-systems-tester-principal`
- `ml-systems-tester-forensic`
- `ml-systems-tester-pragmatic`
