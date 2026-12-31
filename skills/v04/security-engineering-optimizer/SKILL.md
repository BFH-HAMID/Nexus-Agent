---
name: v04-security-engineering-optimizer
description: Performance procedure for security engineering (5 specialist
---

# Performance — Security Engineering

Applies to the 5 `security-engineering-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves zero trust, threat modeling, SBOM, supply chain.
- You need a repeatable performance workflow grounded in trivy, semgrep, cosign.
- The outcome must be judged by CVE exposure, mean time to patch, privilege count.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for CVE exposure and mean time to patch.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `trivy`: inspect state
- `semgrep`: produce evidence
- `cosign`: enforce a guardrail
- `vault`: validate a change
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

- `security-engineering-optimizer-lead`
- `security-engineering-optimizer-senior`
- `security-engineering-optimizer-principal`
- `security-engineering-optimizer-forensic`
- `security-engineering-optimizer-pragmatic`
