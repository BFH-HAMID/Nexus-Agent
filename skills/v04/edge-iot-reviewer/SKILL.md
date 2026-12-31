---
name: v04-edge-iot-reviewer
description: Review procedure for edge & iot (5 specialists)
---

# Review — Edge & IoT

Applies to the 5 `edge-iot-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves firmware, OTA updates, MQTT, offline sync.
- You need a repeatable review workflow grounded in mqtt, esp32, balena.
- The outcome must be judged by battery life, OTA success, offline tolerance.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
4. Record the measurement for battery life and OTA success.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mqtt`: validate a change
- `esp32`: validate a change
- `balena`: validate a change
- `sqlite`: inspect state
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

- `edge-iot-reviewer-lead`
- `edge-iot-reviewer-senior`
- `edge-iot-reviewer-principal`
- `edge-iot-reviewer-forensic`
- `edge-iot-reviewer-pragmatic`
