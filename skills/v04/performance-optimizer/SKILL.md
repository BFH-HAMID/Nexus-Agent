---
name: v04-performance-optimizer
description: Performance procedure for performance engineering (5 special
---

# Performance — Performance Engineering

Applies to the 5 `performance-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves profiling, flame graphs, allocation, benchmarks.
- You need a repeatable performance workflow grounded in py-spy, perf, locust.
- The outcome must be judged by p99 latency, CPU per request, memory peak.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for p99 latency and CPU per request.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `py-spy`: inspect state
- `perf`: validate a change
- `locust`: inspect state
- `k6`: inspect state
- `cProfile`: enforce a guardrail

## Verification checklist

- [ ] `p99 latency` checked against baseline
- [ ] `CPU per request` checked against baseline
- [ ] `memory peak` checked against baseline
- [ ] `GC pauses` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `performance-optimizer-lead`
- `performance-optimizer-senior`
- `performance-optimizer-principal`
- `performance-optimizer-forensic`
- `performance-optimizer-pragmatic`
