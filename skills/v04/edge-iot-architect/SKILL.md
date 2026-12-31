---
name: v04-edge-iot-architect
description: Architecture procedure for edge & iot (5 specialists)
---

# Architecture — Edge & IoT

Applies to the 5 `edge-iot-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves firmware, OTA updates, MQTT, offline sync.
- You need a repeatable architecture workflow grounded in mqtt, esp32, balena.
- The outcome must be judged by battery life, OTA success, offline tolerance.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for battery life and OTA success.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mqtt`: enforce a guardrail
- `esp32`: inspect state
- `balena`: produce evidence
- `sqlite`: enforce a guardrail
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

- `edge-iot-architect-lead`
- `edge-iot-architect-senior`
- `edge-iot-architect-principal`
- `edge-iot-architect-forensic`
- `edge-iot-architect-pragmatic`
