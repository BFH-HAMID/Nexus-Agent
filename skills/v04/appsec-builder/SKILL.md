---
name: v04-appsec-builder
description: Implementation procedure for application security (5 special
---

# Implementation — Application Security

Applies to the 5 `appsec-builder-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OWASP, SAST, DAST, SSRF.
- You need a repeatable implementation workflow grounded in semgrep, bandit, zap.
- The outcome must be judged by finding precision, critical vulns, patch SLA.

## Procedure

1. Write focused, readable code.
2. Keep interfaces narrow.
3. Prefer explicit error handling.
4. Record the measurement for finding precision and critical vulns.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `semgrep`: enforce a guardrail
- `bandit`: enforce a guardrail
- `zap`: inspect state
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

- `appsec-builder-lead`
- `appsec-builder-senior`
- `appsec-builder-principal`
- `appsec-builder-forensic`
- `appsec-builder-pragmatic`
