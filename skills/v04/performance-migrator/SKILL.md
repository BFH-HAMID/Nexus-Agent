---
name: v04-performance-migrator
description: Migration procedure for performance engineering (5 specialis
---

# Migration — Performance Engineering

Applies to the 5 `performance-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves profiling, flame graphs, allocation, benchmarks.
- You need a repeatable migration workflow grounded in py-spy, perf, locust.
- The outcome must be judged by p99 latency, CPU per request, memory peak.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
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

- `performance-migrator-lead`
- `performance-migrator-senior`
- `performance-migrator-principal`
- `performance-migrator-forensic`
- `performance-migrator-pragmatic`
