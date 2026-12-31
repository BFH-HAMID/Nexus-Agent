---
name: v04-appsec-auditor
description: Compliance procedure for application security (5 specialists
---

# Compliance — Application Security

Applies to the 5 `appsec-auditor-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OWASP, SAST, DAST, SSRF.
- You need a repeatable compliance workflow grounded in semgrep, bandit, zap.
- The outcome must be judged by finding precision, critical vulns, patch SLA.

## Procedure

1. Maintain evidence trails.
2. Map controls to obligations.
3. Report gaps without noise.
4. Record the measurement for finding precision and critical vulns.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `semgrep`: produce evidence
- `bandit`: validate a change
- `zap`: enforce a guardrail
- `burp`: inspect state
- `codeql`: produce evidence

## Verification checklist

- [ ] `finding precision` checked against baseline
- [ ] `critical vulns` checked against baseline
- [ ] `patch SLA` checked against baseline
- [ ] `false positive rate` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `appsec-auditor-lead`
- `appsec-auditor-senior`
- `appsec-auditor-principal`
- `appsec-auditor-forensic`
- `appsec-auditor-pragmatic`
