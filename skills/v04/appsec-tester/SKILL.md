---
name: v04-appsec-tester
description: Test procedure for application security (5 specialists)
---

# Test — Application Security

Applies to the 5 `appsec-tester-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OWASP, SAST, DAST, SSRF.
- You need a repeatable test workflow grounded in semgrep, bandit, zap.
- The outcome must be judged by finding precision, critical vulns, patch SLA.

## Procedure

1. Design property and regression tests.
2. Cover failure modes.
3. Eliminate flakiness.
4. Record the measurement for finding precision and critical vulns.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `semgrep`: produce evidence
- `bandit`: inspect state
- `zap`: validate a change
- `burp`: validate a change
- `codeql`: inspect state

## Verification checklist

- [ ] `finding precision` checked against baseline
- [ ] `critical vulns` checked against baseline
- [ ] `patch SLA` checked against baseline
- [ ] `false positive rate` checked against baseline
- [ ] No secrets in diffs or logs
- [ ] Rollback step documented
- [ ] Handoff brief written

## Roles in this guild

- `appsec-tester-lead`
- `appsec-tester-senior`
- `appsec-tester-principal`
- `appsec-tester-forensic`
- `appsec-tester-pragmatic`
