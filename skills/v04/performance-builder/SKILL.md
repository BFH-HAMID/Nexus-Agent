---
name: v04-performance-builder
description: Implementation procedure for performance engineering (5 spec
---

# Implementation — Performance Engineering

Applies to the 5 `performance-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves profiling, flame graphs, allocation, benchmarks.
- You need a repeatable implementation workflow grounded in py-spy, perf, locust.
- The outcome must be judged by p99 latency, CPU per request, memory peak.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for p99 latency and CPU per request.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `py-spy`: validate a change
- `perf`: validate a change
- `locust`: enforce a guardrail
- `k6`: produce evidence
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

- `performance-builder-lead`
- `performance-builder-senior`
- `performance-builder-principal`
- `performance-builder-forensic`
- `performance-builder-pragmatic`
