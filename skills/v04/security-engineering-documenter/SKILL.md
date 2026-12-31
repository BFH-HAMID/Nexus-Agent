---
name: v04-security-engineering-documenter
description: Documentation procedure for security engineering (5 speciali
---

# Documentation — Security Engineering

Applies to the 5 `security-engineering-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves zero trust, threat modeling, SBOM, supply chain.
- You need a repeatable documentation workflow grounded in trivy, semgrep, cosign.
- The outcome must be judged by CVE exposure, mean time to patch, privilege count.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for CVE exposure and mean time to patch.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `trivy`: validate a change
- `semgrep`: produce evidence
- `cosign`: enforce a guardrail
- `vault`: inspect state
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

- `security-engineering-documenter-lead`
- `security-engineering-documenter-senior`
- `security-engineering-documenter-principal`
- `security-engineering-documenter-forensic`
- `security-engineering-documenter-pragmatic`
