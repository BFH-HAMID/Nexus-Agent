---
name: v04-security-engineering-operator
description: Operations procedure for security engineering (5 specialists
---

# Operations — Security Engineering

Applies to the 5 `security-engineering-operator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves zero trust, threat modeling, SBOM, supply chain.
- You need a repeatable operations workflow grounded in trivy, semgrep, cosign.
- The outcome must be judged by CVE exposure, mean time to patch, privilege count.

## Procedure

1. Write actionable runbooks.
2. Define alerts on user impact.
3. Practise recovery.
4. Record the measurement for CVE exposure and mean time to patch.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `trivy`: inspect state
- `semgrep`: validate a change
- `cosign`: produce evidence
- `vault`: enforce a guardrail
- `falco`: produce evidence

## Verification checklist

- [ ] `CVE exposure` checked against baseline
- [ ] `mean time to patch` checked against baseline
- [ ] `privilege count` checked against baseline
- [ ] `audit coverage` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `security-engineering-operator-lead`
- `security-engineering-operator-senior`
- `security-engineering-operator-principal`
- `security-engineering-operator-forensic`
- `security-engineering-operator-pragmatic`
