---
name: v04-observability-operator
description: Operations procedure for observability engineering (5 specia
---

# Operations — Observability Engineering

Applies to the 5 `observability-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves traces, metrics, structured logs, SLOs.
- You need a repeatable operations workflow grounded in opentelemetry, prometheus, grafana.
- The outcome must be judged by MTTD, MTTR, cardinality.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for MTTD and MTTR.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `opentelemetry`: validate a change
- `prometheus`: enforce a guardrail
- `grafana`: validate a change
- `loki`: enforce a guardrail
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

- `observability-operator-lead`
- `observability-operator-senior`
- `observability-operator-principal`
- `observability-operator-forensic`
- `observability-operator-pragmatic`
