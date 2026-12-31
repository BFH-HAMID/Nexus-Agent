# Edge & IoT: Capacity Forecasting

> Domain `edge-iot` · Topic `capacity-forecasting` · v0.4.0 Runbook

## Purpose

Standard operating guidance for capacity forecasting in edge & iot.
Primary signals: battery life, OTA success, offline tolerance, message loss.

## Preconditions

- Current state of `firmware` recorded with timestamp and owner.
- Current state of `OTA updates` recorded with timestamp and owner.
- Current state of `MQTT` recorded with timestamp and owner.
- Current state of `offline sync` recorded with timestamp and owner.
- Current state of `telemetry` recorded with timestamp and owner.
- Approval scope confirmed for any write or dangerous action.
- Rollback artefact identified and tested.

## Procedure

### 1. Prepare

- Prepare firmware using `mqtt`.
- Capture battery life before and after.
- Note any deviation from the expected state.

### 2. Inspect

- Inspect OTA updates using `esp32`.
- Capture OTA success before and after.
- Note any deviation from the expected state.

### 3. Execute

- Execute MQTT using `balena`.
- Capture offline tolerance before and after.
- Note any deviation from the expected state.

### 4. Validate

- Validate offline sync using `sqlite`.
- Capture message loss before and after.
- Note any deviation from the expected state.

### 5. Record

- Record telemetry using `zephyr`.
- Capture battery life before and after.
- Note any deviation from the expected state.

## Decision Table

| Observation | Interpretation | Action |
|---|---|---|
| `battery life` improves | change is effective | proceed to next phase |
| `battery life` regresses | hidden coupling in firmware | pause and investigate |
| `battery life` unchanged | mqtt did not affect the target | revisit hypothesis |

| `OTA success` improves | change is effective | proceed to next phase |
| `OTA success` regresses | hidden coupling in OTA updates | pause and investigate |
| `OTA success` unchanged | esp32 did not affect the target | revisit hypothesis |

| `offline tolerance` improves | change is effective | proceed to next phase |
| `offline tolerance` regresses | hidden coupling in MQTT | pause and investigate |
| `offline tolerance` unchanged | balena did not affect the target | revisit hypothesis |

| `message loss` improves | change is effective | proceed to next phase |
| `message loss` regresses | hidden coupling in offline sync | pause and investigate |
| `message loss` unchanged | sqlite did not affect the target | revisit hypothesis |

## Rollback

1. Stop further writes and preserve the current evidence bundle.
2. Restore the last known-good firmware state.
3. Re-measure battery life and OTA success and confirm parity.
4. Record the incident in `nexus timeline` and attach the trace id.

## Bengali Notes

Edge & IoT এ Capacity Forecasting করার আগে firmware, OTA updates, MQTT যাচাই করুন এবং battery life, OTA success এর বেসলাইন সংরক্ষণ করুন।
