---
name: v04-observability-reviewer
description: Review procedure for observability engineering (5 specialist
---

# Review — Observability Engineering

Applies to the 5 `observability-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves traces, metrics, structured logs, SLOs.
- You need a repeatable review workflow grounded in opentelemetry, prometheus, grafana.
- The outcome must be judged by MTTD, MTTR, cardinality.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
4. Record the measurement for MTTD and MTTR.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `opentelemetry`: enforce a guardrail
- `prometheus`: produce evidence
- `grafana`: validate a change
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

- `observability-reviewer-lead`
- `observability-reviewer-senior`
- `observability-reviewer-principal`
- `observability-reviewer-forensic`
- `observability-reviewer-pragmatic`
