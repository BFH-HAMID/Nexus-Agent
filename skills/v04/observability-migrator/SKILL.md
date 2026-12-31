---
name: v04-observability-migrator
description: Migration procedure for observability engineering (5 special
---

# Migration — Observability Engineering

Applies to the 5 `observability-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves traces, metrics, structured logs, SLOs.
- You need a repeatable migration workflow grounded in opentelemetry, prometheus, grafana.
- The outcome must be judged by MTTD, MTTR, cardinality.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for MTTD and MTTR.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `opentelemetry`: validate a change
- `prometheus`: enforce a guardrail
- `grafana`: produce evidence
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

- `observability-migrator-lead`
- `observability-migrator-senior`
- `observability-migrator-principal`
- `observability-migrator-forensic`
- `observability-migrator-pragmatic`
