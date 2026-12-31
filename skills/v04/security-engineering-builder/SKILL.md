---
name: v04-security-engineering-builder
description: Implementation procedure for security engineering (5 special
---

# Implementation — Security Engineering

Applies to the 5 `security-engineering-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves zero trust, threat modeling, SBOM, supply chain.
- You need a repeatable implementation workflow grounded in trivy, semgrep, cosign.
- The outcome must be judged by CVE exposure, mean time to patch, privilege count.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for CVE exposure and mean time to patch.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `trivy`: enforce a guardrail
- `semgrep`: enforce a guardrail
- `cosign`: inspect state
- `vault`: produce evidence
- `falco`: validate a change

## Verification checklist

- [ ] `CVE exposure` checked against baseline
- [ ] `mean time to patch` checked against baseline
- [ ] `privilege count` checked against baseline
- [ ] `audit coverage` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `security-engineering-builder-lead`
- `security-engineering-builder-senior`
- `security-engineering-builder-principal`
- `security-engineering-builder-forensic`
- `security-engineering-builder-pragmatic`
