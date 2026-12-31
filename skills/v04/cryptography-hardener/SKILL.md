---
name: v04-cryptography-hardener
description: Hardening procedure for cryptographic engineering (5 special
---

# Hardening — Cryptographic Engineering

Applies to the 5 `cryptography-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves key rotation, AEAD, TLS, signing.
- You need a repeatable hardening workflow grounded in openssl, age, cosign.
- The outcome must be judged by key age, cipher agility, entropy.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for key age and cipher agility.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openssl`: validate a change
- `age`: validate a change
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

- `cryptography-hardener-lead`
- `cryptography-hardener-senior`
- `cryptography-hardener-principal`
- `cryptography-hardener-forensic`
- `cryptography-hardener-pragmatic`
