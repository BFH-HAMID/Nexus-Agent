---
name: v04-performance-automator
description: Automation procedure for performance engineering (5 speciali
---

# Automation — Performance Engineering

Applies to the 5 `performance-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves profiling, flame graphs, allocation, benchmarks.
- You need a repeatable automation workflow grounded in py-spy, perf, locust.
- The outcome must be judged by p99 latency, CPU per request, memory peak.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for p99 latency and CPU per request.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `py-spy`: inspect state
- `perf`: enforce a guardrail
- `locust`: validate a change
- `k6`: enforce a guardrail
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

- `performance-automator-lead`
- `performance-automator-senior`
- `performance-automator-principal`
- `performance-automator-forensic`
- `performance-automator-pragmatic`
