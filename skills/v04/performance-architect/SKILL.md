---
name: v04-performance-architect
description: Architecture procedure for performance engineering (5 specia
---

# Architecture — Performance Engineering

Applies to the 5 `performance-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves profiling, flame graphs, allocation, benchmarks.
- You need a repeatable architecture workflow grounded in py-spy, perf, locust.
- The outcome must be judged by p99 latency, CPU per request, memory peak.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for p99 latency and CPU per request.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `py-spy`: enforce a guardrail
- `perf`: enforce a guardrail
- `locust`: enforce a guardrail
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

- `performance-architect-lead`
- `performance-architect-senior`
- `performance-architect-principal`
- `performance-architect-forensic`
- `performance-architect-pragmatic`
