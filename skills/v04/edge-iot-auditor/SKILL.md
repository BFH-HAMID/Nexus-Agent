---
name: v04-edge-iot-auditor
description: Compliance procedure for edge & iot (5 specialists)
---

# Compliance — Edge & IoT

Applies to the 5 `edge-iot-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves firmware, OTA updates, MQTT, offline sync.
- You need a repeatable compliance workflow grounded in mqtt, esp32, balena.
- The outcome must be judged by battery life, OTA success, offline tolerance.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for battery life and OTA success.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mqtt`: enforce a guardrail
- `esp32`: produce evidence
- `balena`: enforce a guardrail
- `sqlite`: produce evidence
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

- `edge-iot-auditor-lead`
- `edge-iot-auditor-senior`
- `edge-iot-auditor-principal`
- `edge-iot-auditor-forensic`
- `edge-iot-auditor-pragmatic`
