---
name: v04-appsec-documenter
description: Documentation procedure for application security (5 speciali
---

# Documentation — Application Security

Applies to the 5 `appsec-documenter-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OWASP, SAST, DAST, SSRF.
- You need a repeatable documentation workflow grounded in semgrep, bandit, zap.
- The outcome must be judged by finding precision, critical vulns, patch SLA.

## Procedure

1. Explain the why, not just the what.
2. Keep examples executable.
3. Link to source of truth.
4. Record the measurement for finding precision and critical vulns.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `semgrep`: validate a change
- `bandit`: produce evidence
- `zap`: produce evidence
- `burp`: inspect state
- `codeql`: validate a change

## Verification checklist

- [ ] `finding precision` checked against baseline
- [ ] `critical vulns` checked against baseline
- [ ] `patch SLA` checked against baseline
- [ ] `false positive rate` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `appsec-documenter-lead`
- `appsec-documenter-senior`
- `appsec-documenter-principal`
- `appsec-documenter-forensic`
- `appsec-documenter-pragmatic`
