---
name: v04-cryptography-documenter
description: Documentation procedure for cryptographic engineering (5 spe
---

# Documentation — Cryptographic Engineering

Applies to the 5 `cryptography-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves key rotation, AEAD, TLS, signing.
- You need a repeatable documentation workflow grounded in openssl, age, cosign.
- The outcome must be judged by key age, cipher agility, entropy.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for key age and cipher agility.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openssl`: produce evidence
- `age`: inspect state
- `cosign`: validate a change
- `kms`: validate a change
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

- `cryptography-documenter-lead`
- `cryptography-documenter-senior`
- `cryptography-documenter-principal`
- `cryptography-documenter-forensic`
- `cryptography-documenter-pragmatic`
