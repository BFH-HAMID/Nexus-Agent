---
name: v04-cryptography-automator
description: Automation procedure for cryptographic engineering (5 specia
---

# Automation — Cryptographic Engineering

Applies to the 5 `cryptography-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves key rotation, AEAD, TLS, signing.
- You need a repeatable automation workflow grounded in openssl, age, cosign.
- The outcome must be judged by key age, cipher agility, entropy.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for key age and cipher agility.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openssl`: enforce a guardrail
- `age`: produce evidence
- `cosign`: enforce a guardrail
- `kms`: produce evidence
- `libsodium`: validate a change

## Verification checklist

- [ ] `key age` checked against baseline
- [ ] `cipher agility` checked against baseline
- [ ] `entropy` checked against baseline
- [ ] `rotation coverage` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `cryptography-automator-lead`
- `cryptography-automator-senior`
- `cryptography-automator-principal`
- `cryptography-automator-forensic`
- `cryptography-automator-pragmatic`
