---
name: v04-appsec-debugger
description: Diagnostics procedure for application security (5 specialist
---

# Diagnostics — Application Security

Applies to the 5 `appsec-debugger-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OWASP, SAST, DAST, SSRF.
- You need a repeatable diagnostics workflow grounded in semgrep, bandit, zap.
- The outcome must be judged by finding precision, critical vulns, patch SLA.

## Procedure

1. Reproduce from minimal evidence.
2. Form falsifiable hypotheses.
3. Record root cause.
4. Record the measurement for finding precision and critical vulns.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `semgrep`: enforce a guardrail
- `bandit`: validate a change
- `zap`: inspect state
- `burp`: produce evidence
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

- `appsec-debugger-lead`
- `appsec-debugger-senior`
- `appsec-debugger-principal`
- `appsec-debugger-forensic`
- `appsec-debugger-pragmatic`
