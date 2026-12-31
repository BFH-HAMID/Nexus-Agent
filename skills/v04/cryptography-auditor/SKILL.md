---
name: v04-cryptography-auditor
description: Compliance procedure for cryptographic engineering (5 specia
---

# Compliance — Cryptographic Engineering

Applies to the 5 `cryptography-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves key rotation, AEAD, TLS, signing.
- You need a repeatable compliance workflow grounded in openssl, age, cosign.
- The outcome must be judged by key age, cipher agility, entropy.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for key age and cipher agility.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openssl`: enforce a guardrail
- `age`: produce evidence
- `cosign`: inspect state
- `kms`: validate a change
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

- `cryptography-auditor-lead`
- `cryptography-auditor-senior`
- `cryptography-auditor-principal`
- `cryptography-auditor-forensic`
- `cryptography-auditor-pragmatic`
