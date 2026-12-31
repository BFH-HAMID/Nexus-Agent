---
name: v04-security-engineering-hardener
description: Hardening procedure for security engineering (5 specialists)
---

# Hardening — Security Engineering

Applies to the 5 `security-engineering-hardener-*` specialists in the v0.4.0 roster.

## When to use

- A task involves zero trust, threat modeling, SBOM, supply chain.
- You need a repeatable hardening workflow grounded in trivy, semgrep, cosign.
- The outcome must be judged by CVE exposure, mean time to patch, privilege count.

## Procedure

1. Reduce privilege and blast radius.
2. Validate all boundaries.
3. Plan for adversarial input.
4. Record the measurement for CVE exposure and mean time to patch.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `trivy`: inspect state
- `semgrep`: inspect state
- `cosign`: validate a change
- `vault`: enforce a guardrail
- `falco`: enforce a guardrail

## Verification checklist

- [ ] `CVE exposure` checked against baseline
- [ ] `mean time to patch` checked against baseline
- [ ] `privilege count` checked against baseline
- [ ] `audit coverage` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `security-engineering-hardener-lead`
- `security-engineering-hardener-senior`
- `security-engineering-hardener-principal`
- `security-engineering-hardener-forensic`
- `security-engineering-hardener-pragmatic`
