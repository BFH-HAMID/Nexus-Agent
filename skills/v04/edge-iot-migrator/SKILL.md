---
name: v04-edge-iot-migrator
description: Migration procedure for edge & iot (5 specialists)
---

# Migration — Edge & IoT

Applies to the 5 `edge-iot-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves firmware, OTA updates, MQTT, offline sync.
- You need a repeatable migration workflow grounded in mqtt, esp32, balena.
- The outcome must be judged by battery life, OTA success, offline tolerance.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for battery life and OTA success.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mqtt`: produce evidence
- `esp32`: produce evidence
- `balena`: inspect state
- `sqlite`: validate a change
- `zephyr`: inspect state

## Verification checklist

- [ ] `battery life` checked against baseline
- [ ] `OTA success` checked against baseline
- [ ] `offline tolerance` checked against baseline
- [ ] `message loss` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `edge-iot-migrator-lead`
- `edge-iot-migrator-senior`
- `edge-iot-migrator-principal`
- `edge-iot-migrator-forensic`
- `edge-iot-migrator-pragmatic`
