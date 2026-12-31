---
name: v04-observability-optimizer
description: Performance procedure for observability engineering (5 speci
---

# Performance — Observability Engineering

Applies to the 5 `observability-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves traces, metrics, structured logs, SLOs.
- You need a repeatable performance workflow grounded in opentelemetry, prometheus, grafana.
- The outcome must be judged by MTTD, MTTR, cardinality.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for MTTD and MTTR.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `opentelemetry`: inspect state
- `prometheus`: inspect state
- `grafana`: inspect state
- `loki`: inspect state
- `jaeger`: enforce a guardrail

## Verification checklist

- [ ] `MTTD` checked against baseline
- [ ] `MTTR` checked against baseline
- [ ] `cardinality` checked against baseline
- [ ] `alert precision` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `observability-optimizer-lead`
- `observability-optimizer-senior`
- `observability-optimizer-principal`
- `observability-optimizer-forensic`
- `observability-optimizer-pragmatic`
