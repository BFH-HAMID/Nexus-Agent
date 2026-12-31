---
name: v04-cryptography-builder
description: Implementation procedure for cryptographic engineering (5 sp
---

# Implementation — Cryptographic Engineering

Applies to the 5 `cryptography-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves key rotation, AEAD, TLS, signing.
- You need a repeatable implementation workflow grounded in openssl, age, cosign.
- The outcome must be judged by key age, cipher agility, entropy.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for key age and cipher agility.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openssl`: enforce a guardrail
- `age`: inspect state
- `cosign`: inspect state
- `kms`: produce evidence
- `libsodium`: enforce a guardrail

## Verification checklist

- [ ] `key age` checked against baseline
- [ ] `cipher agility` checked against baseline
- [ ] `entropy` checked against baseline
- [ ] `rotation coverage` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `cryptography-builder-lead`
- `cryptography-builder-senior`
- `cryptography-builder-principal`
- `cryptography-builder-forensic`
- `cryptography-builder-pragmatic`
