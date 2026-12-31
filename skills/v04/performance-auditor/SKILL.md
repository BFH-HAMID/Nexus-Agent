---
name: v04-performance-auditor
description: Compliance procedure for performance engineering (5 speciali
---

# Compliance — Performance Engineering

Applies to the 5 `performance-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves profiling, flame graphs, allocation, benchmarks.
- You need a repeatable compliance workflow grounded in py-spy, perf, locust.
- The outcome must be judged by p99 latency, CPU per request, memory peak.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for p99 latency and CPU per request.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `py-spy`: enforce a guardrail
- `perf`: inspect state
- `locust`: validate a change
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

- `performance-auditor-lead`
- `performance-auditor-senior`
- `performance-auditor-principal`
- `performance-auditor-forensic`
- `performance-auditor-pragmatic`
