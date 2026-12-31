---
name: v04-edge-iot-hardener
description: Hardening procedure for edge & iot (5 specialists)
---

# Hardening — Edge & IoT

Applies to the 5 `edge-iot-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves firmware, OTA updates, MQTT, offline sync.
- You need a repeatable hardening workflow grounded in mqtt, esp32, balena.
- The outcome must be judged by battery life, OTA success, offline tolerance.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for battery life and OTA success.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mqtt`: inspect state
- `esp32`: inspect state
- `balena`: inspect state
- `sqlite`: validate a change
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

- `edge-iot-hardener-lead`
- `edge-iot-hardener-senior`
- `edge-iot-hardener-principal`
- `edge-iot-hardener-forensic`
- `edge-iot-hardener-pragmatic`
