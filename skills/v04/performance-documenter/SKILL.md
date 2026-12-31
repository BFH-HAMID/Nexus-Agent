---
name: v04-performance-documenter
description: Documentation procedure for performance engineering (5 speci
---

# Documentation — Performance Engineering

Applies to the 5 `performance-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves profiling, flame graphs, allocation, benchmarks.
- You need a repeatable documentation workflow grounded in py-spy, perf, locust.
- The outcome must be judged by p99 latency, CPU per request, memory peak.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for p99 latency and CPU per request.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `py-spy`: inspect state
- `perf`: inspect state
- `locust`: produce evidence
- `k6`: produce evidence
- `cProfile`: produce evidence

## Verification checklist

- [ ] `p99 latency` checked against baseline
- [ ] `CPU per request` checked against baseline
- [ ] `memory peak` checked against baseline
- [ ] `GC pauses` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `performance-documenter-lead`
- `performance-documenter-senior`
- `performance-documenter-principal`
- `performance-documenter-forensic`
- `performance-documenter-pragmatic`
