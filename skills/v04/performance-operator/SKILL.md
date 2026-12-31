---
name: v04-performance-operator
description: Operations procedure for performance engineering (5 speciali
---

# Operations — Performance Engineering

Applies to the 5 `performance-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves profiling, flame graphs, allocation, benchmarks.
- You need a repeatable operations workflow grounded in py-spy, perf, locust.
- The outcome must be judged by p99 latency, CPU per request, memory peak.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for p99 latency and CPU per request.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `py-spy`: inspect state
- `perf`: inspect state
- `locust`: enforce a guardrail
- `k6`: inspect state
- `cProfile`: validate a change

## Verification checklist

- [ ] `p99 latency` checked against baseline
- [ ] `CPU per request` checked against baseline
- [ ] `memory peak` checked against baseline
- [ ] `GC pauses` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `performance-operator-lead`
- `performance-operator-senior`
- `performance-operator-principal`
- `performance-operator-forensic`
- `performance-operator-pragmatic`
