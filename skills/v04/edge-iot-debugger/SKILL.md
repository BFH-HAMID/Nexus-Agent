---
name: v04-edge-iot-debugger
description: Diagnostics procedure for edge & iot (5 specialists)
---

# Diagnostics — Edge & IoT

Applies to the 5 `edge-iot-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves firmware, OTA updates, MQTT, offline sync.
- You need a repeatable diagnostics workflow grounded in mqtt, esp32, balena.
- The outcome must be judged by battery life, OTA success, offline tolerance.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for battery life and OTA success.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `mqtt`: validate a change
- `esp32`: enforce a guardrail
- `balena`: enforce a guardrail
- `sqlite`: enforce a guardrail
- `zephyr`: produce evidence

## Verification checklist

- [ ] `battery life` checked against baseline
- [ ] `OTA success` checked against baseline
- [ ] `offline tolerance` checked against baseline
- [ ] `message loss` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `edge-iot-debugger-lead`
- `edge-iot-debugger-senior`
- `edge-iot-debugger-principal`
- `edge-iot-debugger-forensic`
- `edge-iot-debugger-pragmatic`
