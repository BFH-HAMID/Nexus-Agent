---
name: v04-edge-iot-documenter
description: Documentation procedure for edge & iot (5 specialists)
---

# Documentation — Edge & IoT

Applies to the 5 `edge-iot-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves firmware, OTA updates, MQTT, offline sync.
- You need a repeatable documentation workflow grounded in mqtt, esp32, balena.
- The outcome must be judged by battery life, OTA success, offline tolerance.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for battery life and OTA success.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mqtt`: validate a change
- `esp32`: inspect state
- `balena`: inspect state
- `sqlite`: enforce a guardrail
- `zephyr`: produce evidence

## Verification checklist

- [ ] `battery life` checked against baseline
- [ ] `OTA success` checked against baseline
- [ ] `offline tolerance` checked against baseline
- [ ] `message loss` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `edge-iot-documenter-lead`
- `edge-iot-documenter-senior`
- `edge-iot-documenter-principal`
- `edge-iot-documenter-forensic`
- `edge-iot-documenter-pragmatic`
