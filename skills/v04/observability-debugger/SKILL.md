---
name: v04-observability-debugger
description: Diagnostics procedure for observability engineering (5 speci
---

# Diagnostics — Observability Engineering

Applies to the 5 `observability-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves traces, metrics, structured logs, SLOs.
- You need a repeatable diagnostics workflow grounded in opentelemetry, prometheus, grafana.
- The outcome must be judged by MTTD, MTTR, cardinality.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for MTTD and MTTR.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `opentelemetry`: produce evidence
- `prometheus`: inspect state
- `grafana`: enforce a guardrail
- `loki`: produce evidence
- `jaeger`: inspect state

## Verification checklist

- [ ] `MTTD` checked against baseline
- [ ] `MTTR` checked against baseline
- [ ] `cardinality` checked against baseline
- [ ] `alert precision` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `observability-debugger-lead`
- `observability-debugger-senior`
- `observability-debugger-principal`
- `observability-debugger-forensic`
- `observability-debugger-pragmatic`
