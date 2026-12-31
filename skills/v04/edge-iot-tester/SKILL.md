---
name: v04-edge-iot-tester
description: Test procedure for edge & iot (5 specialists)
---

# Test — Edge & IoT

Applies to the 5 `edge-iot-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves firmware, OTA updates, MQTT, offline sync.
- You need a repeatable test workflow grounded in mqtt, esp32, balena.
- The outcome must be judged by battery life, OTA success, offline tolerance.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for battery life and OTA success.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mqtt`: validate a change
- `esp32`: produce evidence
- `balena`: validate a change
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

- `edge-iot-tester-lead`
- `edge-iot-tester-senior`
- `edge-iot-tester-principal`
- `edge-iot-tester-forensic`
- `edge-iot-tester-pragmatic`
