---
name: v04-observability-tester
description: Test procedure for observability engineering (5 specialists)
---

# Test — Observability Engineering

Applies to the 5 `observability-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves traces, metrics, structured logs, SLOs.
- You need a repeatable test workflow grounded in opentelemetry, prometheus, grafana.
- The outcome must be judged by MTTD, MTTR, cardinality.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for MTTD and MTTR.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `opentelemetry`: produce evidence
- `prometheus`: validate a change
- `grafana`: validate a change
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

- `observability-tester-lead`
- `observability-tester-senior`
- `observability-tester-principal`
- `observability-tester-forensic`
- `observability-tester-pragmatic`
