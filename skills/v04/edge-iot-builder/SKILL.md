---
name: v04-edge-iot-builder
description: Implementation procedure for edge & iot (5 specialists)
---

# Implementation — Edge & IoT

Applies to the 5 `edge-iot-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves firmware, OTA updates, MQTT, offline sync.
- You need a repeatable implementation workflow grounded in mqtt, esp32, balena.
- The outcome must be judged by battery life, OTA success, offline tolerance.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for battery life and OTA success.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mqtt`: validate a change
- `esp32`: validate a change
- `balena`: inspect state
- `sqlite`: inspect state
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

- `edge-iot-builder-lead`
- `edge-iot-builder-senior`
- `edge-iot-builder-principal`
- `edge-iot-builder-forensic`
- `edge-iot-builder-pragmatic`
