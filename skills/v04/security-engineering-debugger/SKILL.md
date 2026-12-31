---
name: v04-security-engineering-debugger
description: Diagnostics procedure for security engineering (5 specialist
---

# Diagnostics — Security Engineering

Applies to the 5 `security-engineering-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves zero trust, threat modeling, SBOM, supply chain.
- You need a repeatable diagnostics workflow grounded in trivy, semgrep, cosign.
- The outcome must be judged by CVE exposure, mean time to patch, privilege count.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for CVE exposure and mean time to patch.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `trivy`: produce evidence
- `semgrep`: validate a change
- `cosign`: enforce a guardrail
- `vault`: inspect state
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

- `security-engineering-debugger-lead`
- `security-engineering-debugger-senior`
- `security-engineering-debugger-principal`
- `security-engineering-debugger-forensic`
- `security-engineering-debugger-pragmatic`
