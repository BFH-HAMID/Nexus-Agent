---
name: v04-observability-hardener
description: Hardening procedure for observability engineering (5 special
---

# Hardening — Observability Engineering

Applies to the 5 `observability-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves traces, metrics, structured logs, SLOs.
- You need a repeatable hardening workflow grounded in opentelemetry, prometheus, grafana.
- The outcome must be judged by MTTD, MTTR, cardinality.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for MTTD and MTTR.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `opentelemetry`: validate a change
- `prometheus`: validate a change
- `grafana`: validate a change
- `loki`: enforce a guardrail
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

- `observability-hardener-lead`
- `observability-hardener-senior`
- `observability-hardener-principal`
- `observability-hardener-forensic`
- `observability-hardener-pragmatic`
