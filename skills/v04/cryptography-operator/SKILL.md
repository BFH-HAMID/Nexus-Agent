---
name: v04-cryptography-operator
description: Operations procedure for cryptographic engineering (5 specia
---

# Operations — Cryptographic Engineering

Applies to the 5 `cryptography-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves key rotation, AEAD, TLS, signing.
- You need a repeatable operations workflow grounded in openssl, age, cosign.
- The outcome must be judged by key age, cipher agility, entropy.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for key age and cipher agility.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openssl`: enforce a guardrail
- `age`: validate a change
- `cosign`: inspect state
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

- `cryptography-operator-lead`
- `cryptography-operator-senior`
- `cryptography-operator-principal`
- `cryptography-operator-forensic`
- `cryptography-operator-pragmatic`
