---
name: v04-appsec-optimizer
description: Performance procedure for application security (5 specialist
---

# Performance — Application Security

Applies to the 5 `appsec-optimizer-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OWASP, SAST, DAST, SSRF.
- You need a repeatable performance workflow grounded in semgrep, bandit, zap.
- The outcome must be judged by finding precision, critical vulns, patch SLA.

## Procedure

1. Measure before tuning.
2. Profile hot paths.
3. Verify gains with benchmarks.
4. Record the measurement for finding precision and critical vulns.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `semgrep`: validate a change
- `bandit`: produce evidence
- `zap`: inspect state
- `burp`: produce evidence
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

- `appsec-optimizer-lead`
- `appsec-optimizer-senior`
- `appsec-optimizer-principal`
- `appsec-optimizer-forensic`
- `appsec-optimizer-pragmatic`
