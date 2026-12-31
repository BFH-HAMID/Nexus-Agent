---
name: v04-cryptography-reviewer
description: Review procedure for cryptographic engineering (5 specialist
---

# Review — Cryptographic Engineering

Applies to the 5 `cryptography-reviewer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves key rotation, AEAD, TLS, signing.
- You need a repeatable review workflow grounded in openssl, age, cosign.
- The outcome must be judged by key age, cipher agility, entropy.

## Procedure

1. Check diffs for correctness.
2. Flag hidden coupling.
3. Verify test evidence.
4. Record the measurement for key age and cipher agility.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openssl`: validate a change
- `age`: enforce a guardrail
- `cosign`: validate a change
- `kms`: validate a change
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

- `cryptography-reviewer-lead`
- `cryptography-reviewer-senior`
- `cryptography-reviewer-principal`
- `cryptography-reviewer-forensic`
- `cryptography-reviewer-pragmatic`
