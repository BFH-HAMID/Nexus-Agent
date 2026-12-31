---
name: v04-edge-iot-operator
description: Operations procedure for edge & iot (5 specialists)
---

# Operations — Edge & IoT

Applies to the 5 `edge-iot-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves firmware, OTA updates, MQTT, offline sync.
- You need a repeatable operations workflow grounded in mqtt, esp32, balena.
- The outcome must be judged by battery life, OTA success, offline tolerance.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for battery life and OTA success.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mqtt`: produce evidence
- `esp32`: inspect state
- `balena`: enforce a guardrail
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

- `edge-iot-operator-lead`
- `edge-iot-operator-senior`
- `edge-iot-operator-principal`
- `edge-iot-operator-forensic`
- `edge-iot-operator-pragmatic`
