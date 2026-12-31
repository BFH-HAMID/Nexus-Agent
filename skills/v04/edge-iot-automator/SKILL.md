---
name: v04-edge-iot-automator
description: Automation procedure for edge & iot (5 specialists)
---

# Automation — Edge & IoT

Applies to the 5 `edge-iot-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves firmware, OTA updates, MQTT, offline sync.
- You need a repeatable automation workflow grounded in mqtt, esp32, balena.
- The outcome must be judged by battery life, OTA success, offline tolerance.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for battery life and OTA success.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mqtt`: validate a change
- `esp32`: validate a change
- `balena`: enforce a guardrail
- `sqlite`: produce evidence
- `zephyr`: enforce a guardrail

## Verification checklist

- [ ] `battery life` checked against baseline
- [ ] `OTA success` checked against baseline
- [ ] `offline tolerance` checked against baseline
- [ ] `message loss` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `edge-iot-automator-lead`
- `edge-iot-automator-senior`
- `edge-iot-automator-principal`
- `edge-iot-automator-forensic`
- `edge-iot-automator-pragmatic`
