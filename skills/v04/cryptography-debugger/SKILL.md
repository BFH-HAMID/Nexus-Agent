---
name: v04-cryptography-debugger
description: Diagnostics procedure for cryptographic engineering (5 speci
---

# Diagnostics — Cryptographic Engineering

Applies to the 5 `cryptography-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves key rotation, AEAD, TLS, signing.
- You need a repeatable diagnostics workflow grounded in openssl, age, cosign.
- The outcome must be judged by key age, cipher agility, entropy.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for key age and cipher agility.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openssl`: inspect state
- `age`: produce evidence
- `cosign`: produce evidence
- `kms`: inspect state
- `libsodium`: inspect state

## Verification checklist

- [ ] `key age` checked against baseline
- [ ] `cipher agility` checked against baseline
- [ ] `entropy` checked against baseline
- [ ] `rotation coverage` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `cryptography-debugger-lead`
- `cryptography-debugger-senior`
- `cryptography-debugger-principal`
- `cryptography-debugger-forensic`
- `cryptography-debugger-pragmatic`
