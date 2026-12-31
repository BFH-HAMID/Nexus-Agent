---
name: v04-observability-builder
description: Implementation procedure for observability engineering (5 sp
---

# Implementation — Observability Engineering

Applies to the 5 `observability-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves traces, metrics, structured logs, SLOs.
- You need a repeatable implementation workflow grounded in opentelemetry, prometheus, grafana.
- The outcome must be judged by MTTD, MTTR, cardinality.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for MTTD and MTTR.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `opentelemetry`: inspect state
- `prometheus`: produce evidence
- `grafana`: produce evidence
- `loki`: validate a change
- `jaeger`: validate a change

## Verification checklist

- [ ] `MTTD` checked against baseline
- [ ] `MTTR` checked against baseline
- [ ] `cardinality` checked against baseline
- [ ] `alert precision` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `observability-builder-lead`
- `observability-builder-senior`
- `observability-builder-principal`
- `observability-builder-forensic`
- `observability-builder-pragmatic`
