---
name: v04-observability-documenter
description: Documentation procedure for observability engineering (5 spe
---

# Documentation — Observability Engineering

Applies to the 5 `observability-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves traces, metrics, structured logs, SLOs.
- You need a repeatable documentation workflow grounded in opentelemetry, prometheus, grafana.
- The outcome must be judged by MTTD, MTTR, cardinality.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for MTTD and MTTR.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `opentelemetry`: inspect state
- `prometheus`: inspect state
- `grafana`: inspect state
- `loki`: validate a change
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

- `observability-documenter-lead`
- `observability-documenter-senior`
- `observability-documenter-principal`
- `observability-documenter-forensic`
- `observability-documenter-pragmatic`
