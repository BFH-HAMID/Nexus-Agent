---
name: v04-observability-architect
description: Architecture procedure for observability engineering (5 spec
---

# Architecture — Observability Engineering

Applies to the 5 `observability-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves traces, metrics, structured logs, SLOs.
- You need a repeatable architecture workflow grounded in opentelemetry, prometheus, grafana.
- The outcome must be judged by MTTD, MTTR, cardinality.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for MTTD and MTTR.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `opentelemetry`: inspect state
- `prometheus`: enforce a guardrail
- `grafana`: produce evidence
- `loki`: inspect state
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

- `observability-architect-lead`
- `observability-architect-senior`
- `observability-architect-principal`
- `observability-architect-forensic`
- `observability-architect-pragmatic`
