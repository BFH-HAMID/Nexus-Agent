---
name: v04-performance-reviewer
description: Review procedure for performance engineering (5 specialists)
---

# Review — Performance Engineering

Applies to the 5 `performance-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves profiling, flame graphs, allocation, benchmarks.
- You need a repeatable review workflow grounded in py-spy, perf, locust.
- The outcome must be judged by p99 latency, CPU per request, memory peak.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
4. Record the measurement for p99 latency and CPU per request.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `py-spy`: enforce a guardrail
- `perf`: produce evidence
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

- `performance-reviewer-lead`
- `performance-reviewer-senior`
- `performance-reviewer-principal`
- `performance-reviewer-forensic`
- `performance-reviewer-pragmatic`
