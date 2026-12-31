---
name: v04-cryptography-architect
description: Architecture procedure for cryptographic engineering (5 spec
---

# Architecture — Cryptographic Engineering

Applies to the 5 `cryptography-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves key rotation, AEAD, TLS, signing.
- You need a repeatable architecture workflow grounded in openssl, age, cosign.
- The outcome must be judged by key age, cipher agility, entropy.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for key age and cipher agility.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openssl`: validate a change
- `age`: produce evidence
- `cosign`: enforce a guardrail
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

- `cryptography-architect-lead`
- `cryptography-architect-senior`
- `cryptography-architect-principal`
- `cryptography-architect-forensic`
- `cryptography-architect-pragmatic`
