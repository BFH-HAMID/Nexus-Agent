---
name: v04-cryptography-migrator
description: Migration procedure for cryptographic engineering (5 special
---

# Migration — Cryptographic Engineering

Applies to the 5 `cryptography-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves key rotation, AEAD, TLS, signing.
- You need a repeatable migration workflow grounded in openssl, age, cosign.
- The outcome must be judged by key age, cipher agility, entropy.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for key age and cipher agility.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openssl`: inspect state
- `age`: enforce a guardrail
- `cosign`: produce evidence
- `kms`: inspect state
- `libsodium`: produce evidence

## Verification checklist

- [ ] `key age` checked against baseline
- [ ] `cipher agility` checked against baseline
- [ ] `entropy` checked against baseline
- [ ] `rotation coverage` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `cryptography-migrator-lead`
- `cryptography-migrator-senior`
- `cryptography-migrator-principal`
- `cryptography-migrator-forensic`
- `cryptography-migrator-pragmatic`
