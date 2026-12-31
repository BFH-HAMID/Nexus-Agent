---
name: v04-performance-hardener
description: Hardening procedure for performance engineering (5 specialis
---

# Hardening — Performance Engineering

Applies to the 5 `performance-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves profiling, flame graphs, allocation, benchmarks.
- You need a repeatable hardening workflow grounded in py-spy, perf, locust.
- The outcome must be judged by p99 latency, CPU per request, memory peak.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for p99 latency and CPU per request.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `py-spy`: inspect state
- `perf`: enforce a guardrail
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

- `performance-hardener-lead`
- `performance-hardener-senior`
- `performance-hardener-principal`
- `performance-hardener-forensic`
- `performance-hardener-pragmatic`
