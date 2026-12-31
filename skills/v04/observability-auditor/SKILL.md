---
name: v04-observability-auditor
description: Compliance procedure for observability engineering (5 specia
---

# Compliance — Observability Engineering

Applies to the 5 `observability-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves traces, metrics, structured logs, SLOs.
- You need a repeatable compliance workflow grounded in opentelemetry, prometheus, grafana.
- The outcome must be judged by MTTD, MTTR, cardinality.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for MTTD and MTTR.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `opentelemetry`: enforce a guardrail
- `prometheus`: enforce a guardrail
- `grafana`: validate a change
- `loki`: produce evidence
- `jaeger`: produce evidence

## Verification checklist

- [ ] `MTTD` checked against baseline
- [ ] `MTTR` checked against baseline
- [ ] `cardinality` checked against baseline
- [ ] `alert precision` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `observability-auditor-lead`
- `observability-auditor-senior`
- `observability-auditor-principal`
- `observability-auditor-forensic`
- `observability-auditor-pragmatic`
