---
name: v04-performance-tester
description: Test procedure for performance engineering (5 specialists)
---

# Test — Performance Engineering

Applies to the 5 `performance-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves profiling, flame graphs, allocation, benchmarks.
- You need a repeatable test workflow grounded in py-spy, perf, locust.
- The outcome must be judged by p99 latency, CPU per request, memory peak.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for p99 latency and CPU per request.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `py-spy`: enforce a guardrail
- `perf`: produce evidence
- `locust`: enforce a guardrail
- `k6`: inspect state
- `cProfile`: inspect state

## Verification checklist

- [ ] `p99 latency` checked against baseline
- [ ] `CPU per request` checked against baseline
- [ ] `memory peak` checked against baseline
- [ ] `GC pauses` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `performance-tester-lead`
- `performance-tester-senior`
- `performance-tester-principal`
- `performance-tester-forensic`
- `performance-tester-pragmatic`
