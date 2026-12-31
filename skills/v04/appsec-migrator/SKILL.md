---
name: v04-appsec-migrator
description: Migration procedure for application security (5 specialists)
---

# Migration — Application Security

Applies to the 5 `appsec-migrator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OWASP, SAST, DAST, SSRF.
- You need a repeatable migration workflow grounded in semgrep, bandit, zap.
- The outcome must be judged by finding precision, critical vulns, patch SLA.

## Procedure

1. Plan zero-downtime transitions.
2. Keep rollback paths explicit.
3. Validate dual-read parity.
4. Record the measurement for finding precision and critical vulns.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `semgrep`: produce evidence
- `bandit`: produce evidence
- `zap`: enforce a guardrail
- `burp`: validate a change
- `codeql`: enforce a guardrail

## Verification checklist

- [ ] `finding precision` checked against baseline
- [ ] `critical vulns` checked against baseline
- [ ] `patch SLA` checked against baseline
- [ ] `false positive rate` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `appsec-migrator-lead`
- `appsec-migrator-senior`
- `appsec-migrator-principal`
- `appsec-migrator-forensic`
- `appsec-migrator-pragmatic`
