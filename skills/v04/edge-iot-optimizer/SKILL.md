---
name: v04-edge-iot-optimizer
description: Performance procedure for edge & iot (5 specialists)
---

# Performance — Edge & IoT

Applies to the 5 `edge-iot-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves firmware, OTA updates, MQTT, offline sync.
- You need a repeatable performance workflow grounded in mqtt, esp32, balena.
- The outcome must be judged by battery life, OTA success, offline tolerance.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for battery life and OTA success.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mqtt`: validate a change
- `esp32`: enforce a guardrail
- `balena`: produce evidence
- `sqlite`: validate a change
- `zephyr`: validate a change

## Verification checklist

- [ ] `battery life` checked against baseline
- [ ] `OTA success` checked against baseline
- [ ] `offline tolerance` checked against baseline
- [ ] `message loss` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `edge-iot-optimizer-lead`
- `edge-iot-optimizer-senior`
- `edge-iot-optimizer-principal`
- `edge-iot-optimizer-forensic`
- `edge-iot-optimizer-pragmatic`
