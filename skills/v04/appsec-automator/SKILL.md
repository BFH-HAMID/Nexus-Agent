---
name: v04-appsec-automator
description: Automation procedure for application security (5 specialists
---

# Automation — Application Security

Applies to the 5 `appsec-automator-*` specialists in the v0.4.0 roster.

## When to use

- A task involves OWASP, SAST, DAST, SSRF.
- You need a repeatable automation workflow grounded in semgrep, bandit, zap.
- The outcome must be judged by finding precision, critical vulns, patch SLA.

## Procedure

1. Remove repeat manual toil.
2. Make jobs idempotent.
3. Guard against partial failure.
4. Record the measurement for finding precision and critical vulns.
5. List the roles consulted and attach the verification command output.

## Tool notes

- `semgrep`: inspect state
- `bandit`: inspect state
- `zap`: produce evidence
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

- `appsec-automator-lead`
- `appsec-automator-senior`
- `appsec-automator-principal`
- `appsec-automator-forensic`
- `appsec-automator-pragmatic`
