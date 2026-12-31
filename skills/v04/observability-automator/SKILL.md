---
name: v04-observability-automator
description: Automation procedure for observability engineering (5 specia
---

# Automation — Observability Engineering

Applies to the 5 `observability-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves traces, metrics, structured logs, SLOs.
- You need a repeatable automation workflow grounded in opentelemetry, prometheus, grafana.
- The outcome must be judged by MTTD, MTTR, cardinality.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for MTTD and MTTR.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `opentelemetry`: produce evidence
- `prometheus`: enforce a guardrail
- `grafana`: enforce a guardrail
- `loki`: produce evidence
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

- `observability-automator-lead`
- `observability-automator-senior`
- `observability-automator-principal`
- `observability-automator-forensic`
- `observability-automator-pragmatic`
