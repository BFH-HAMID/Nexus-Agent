---
name: v04-security-engineering-tester
description: Test procedure for security engineering (5 specialists)
---

# Test — Security Engineering

Applies to the 5 `security-engineering-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves zero trust, threat modeling, SBOM, supply chain.
- You need a repeatable test workflow grounded in trivy, semgrep, cosign.
- The outcome must be judged by CVE exposure, mean time to patch, privilege count.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for CVE exposure and mean time to patch.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `trivy`: validate a change
- `semgrep`: validate a change
- `cosign`: produce evidence
- `vault`: produce evidence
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

- `security-engineering-tester-lead`
- `security-engineering-tester-senior`
- `security-engineering-tester-principal`
- `security-engineering-tester-forensic`
- `security-engineering-tester-pragmatic`
