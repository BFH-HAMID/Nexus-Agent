---
name: v04-security-engineering-migrator
description: Migration procedure for security engineering (5 specialists)
---

# Migration — Security Engineering

Applies to the 5 `security-engineering-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves zero trust, threat modeling, SBOM, supply chain.
- You need a repeatable migration workflow grounded in trivy, semgrep, cosign.
- The outcome must be judged by CVE exposure, mean time to patch, privilege count.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for CVE exposure and mean time to patch.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `trivy`: validate a change
- `semgrep`: validate a change
- `cosign`: validate a change
- `vault`: inspect state
- `falco`: inspect state

## Verification checklist

- [ ] `CVE exposure` checked against baseline
- [ ] `mean time to patch` checked against baseline
- [ ] `privilege count` checked against baseline
- [ ] `audit coverage` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `security-engineering-migrator-lead`
- `security-engineering-migrator-senior`
- `security-engineering-migrator-principal`
- `security-engineering-migrator-forensic`
- `security-engineering-migrator-pragmatic`
