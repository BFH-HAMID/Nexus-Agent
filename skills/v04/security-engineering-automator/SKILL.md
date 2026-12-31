---
name: v04-security-engineering-automator
description: Automation procedure for security engineering (5 specialists
---

# Automation — Security Engineering

Applies to the 5 `security-engineering-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves zero trust, threat modeling, SBOM, supply chain.
- You need a repeatable automation workflow grounded in trivy, semgrep, cosign.
- The outcome must be judged by CVE exposure, mean time to patch, privilege count.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for CVE exposure and mean time to patch.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `trivy`: validate a change
- `semgrep`: validate a change
- `cosign`: inspect state
- `vault`: enforce a guardrail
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

- `security-engineering-automator-lead`
- `security-engineering-automator-senior`
- `security-engineering-automator-principal`
- `security-engineering-automator-forensic`
- `security-engineering-automator-pragmatic`
