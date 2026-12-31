---
name: v04-security-engineering-architect
description: Architecture procedure for security engineering (5 specialis
---

# Architecture — Security Engineering

Applies to the 5 `security-engineering-architect-*` specialists in the v0.4.0 roster.

## When to use

- A task involves zero trust, threat modeling, SBOM, supply chain.
- You need a repeatable architecture workflow grounded in trivy, semgrep, cosign.
- The outcome must be judged by CVE exposure, mean time to patch, privilege count.

## Procedure

1. Design boundaries and contracts.
2. Document decision records.
3. Enforce dependency direction.
4. Record the measurement for CVE exposure and mean time to patch.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `trivy`: produce evidence
- `semgrep`: enforce a guardrail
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

- `security-engineering-architect-lead`
- `security-engineering-architect-senior`
- `security-engineering-architect-principal`
- `security-engineering-architect-forensic`
- `security-engineering-architect-pragmatic`
