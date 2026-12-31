---
name: v04-performance-debugger
description: Diagnostics procedure for performance engineering (5 special
---

# Diagnostics — Performance Engineering

Applies to the 5 `performance-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves profiling, flame graphs, allocation, benchmarks.
- You need a repeatable diagnostics workflow grounded in py-spy, perf, locust.
- The outcome must be judged by p99 latency, CPU per request, memory peak.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for p99 latency and CPU per request.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `py-spy`: inspect state
- `perf`: produce evidence
- `locust`: enforce a guardrail
- `k6`: enforce a guardrail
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

- `performance-debugger-lead`
- `performance-debugger-senior`
- `performance-debugger-principal`
- `performance-debugger-forensic`
- `performance-debugger-pragmatic`
