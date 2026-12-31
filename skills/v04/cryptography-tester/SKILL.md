---
name: v04-cryptography-tester
description: Test procedure for cryptographic engineering (5 specialists)
---

# Test — Cryptographic Engineering

Applies to the 5 `cryptography-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves key rotation, AEAD, TLS, signing.
- You need a repeatable test workflow grounded in openssl, age, cosign.
- The outcome must be judged by key age, cipher agility, entropy.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for key age and cipher agility.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `openssl`: enforce a guardrail
- `age`: inspect state
- `cosign`: enforce a guardrail
- `kms`: validate a change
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

- `cryptography-tester-lead`
- `cryptography-tester-senior`
- `cryptography-tester-principal`
- `cryptography-tester-forensic`
- `cryptography-tester-pragmatic`
